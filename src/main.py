import argparse
import json
import os
import sys
from crawler_generic import GenericCrawler
from extractor import extract_profile_data
import pandas as pd
from analysis import analyze_college
from report_generator import generate_markdown_report
from colleges import COLLEGES

def generate_config_template(output_file="crawlers_config.json"):
    """
    Generates a template configuration file for all colleges listed in colleges.py
    """
    config = {}
    if os.path.exists(output_file):
        with open(output_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
            
    for category, colleges in COLLEGES.items():
        for college_name, url in colleges.items():
            key = college_name # Simple key
            if key not in config:
                config[key] = {
                    "name": college_name,
                    "base_url": url,
                    "list_url": url + "szdw/", # Common guess, user must verify
                    "list_item_selector": "TODO: CSS selector for list item (e.g. .list li)",
                    "name_selector": "TODO: CSS selector for name (e.g. a::text)",
                    "link_selector": "TODO: CSS selector for link (e.g. a::href)",
                    "content_selector": "TODO: CSS selector for bio content (e.g. .article-content)"
                }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)
    print(f"Generated config template at {output_file}")

def run_crawler(college_key, config_file):
    crawler = GenericCrawler(config_file)
    results = crawler.crawl_college(college_key)
    
    if not results:
        print("No results found. Check your selectors in crawlers_config.json")
        return

    output_file = os.path.join("data", f"{college_key}_raw.csv")
    pd.DataFrame(results).to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"Saved raw data to {output_file}")

def process_data(input_file):
    if not os.path.exists(input_file):
        print(f"Input file {input_file} not found")
        return

    df = pd.read_csv(input_file)
    print(f"Processing {len(df)} profiles...")
    
    # Process each row
    extracted_data = []
    for idx, row in df.iterrows():
        bio = row.get('bio', row.get('bio_text', row.get('content', '')))
        if not bio or pd.isna(bio):
            continue
            
        print(f"Extracting info for {row.get('name')}...")
        # Use LLM (or mock)
        info = extract_profile_data(bio, use_llm=True) # Change to True if API key set
        
        # Merge info back
        data = row.to_dict()
        data.update(info)
        extracted_data.append(data)
        
    output_file = input_file.replace("_raw.csv", "_processed.csv")
    pd.DataFrame(extracted_data).to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"Saved processed data to {output_file}")

def main():
    parser = argparse.ArgumentParser(description="RUC Professor Analysis Tool")
    subparsers = parser.add_subparsers(dest="command")
    
    # Init command
    subparsers.add_parser("init", help="Generate config template for all colleges")
    
    # Crawl command
    crawl_parser = subparsers.add_parser("crawl", help="Crawl a specific college")
    crawl_parser.add_argument("college", help="Key of the college in config (e.g. '信息学院')")
    crawl_parser.add_argument("--config", default="crawlers_config.json", help="Path to config file")

    # Process command
    process_parser = subparsers.add_parser("process", help="Process raw data with LLM extraction")
    process_parser.add_argument("file", help="Path to raw csv file")
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Generate plots and stats")
    analyze_parser.add_argument("file", help="Path to processed csv file")
# Report command
    report_parser = subparsers.add_parser("report", help="Generate Markdown report")
    report_parser.add_argument("file", help="Path to processed csv file")

    args = parser.parse_args()
    
    if args.command == "init":
        generate_config_template()
    elif args.command == "crawl":
        run_crawler(args.college, args.config)
    elif args.command == "process":
        process_data(args.file)
    elif args.command == "analyze":
        analyze_college(args.file)
    elif args.command == "report":
        generate_markdown_report(args.file)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
