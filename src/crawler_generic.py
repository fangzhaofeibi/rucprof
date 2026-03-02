import json
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Union
from urllib.parse import urljoin
import time
import os

class GenericCrawler:
    def __init__(self, config_file: str):
        self.config_file = config_file
        with open(config_file, 'r', encoding='utf-8') as f:
            self.configs = json.load(f)

    def extract_text(self, element, selector: str) -> str:
        """
        Helper to extract text or attribute based on a simple string format:
        'css_selector::attr_name' or Just 'css_selector' for text.
        If selector starts with '::', it applies to the element itself.
        """
        if "::" in selector:
            css, attr = selector.split("::")
            if not css:
                # Element itself
                target = element
            else:
                matches = element.select(css)
                target = matches[0] if matches else None
                
            if target:
                if attr == "text":
                    return target.get_text(separator=" ", strip=True) # Use separator to handle br tags
                
                # Handle Scrapy-style ::attr(name)
                if attr.startswith("attr(") and attr.endswith(")"):
                    attr = attr[5:-1]
                    
                return target.get(attr, "").strip()
        else:
            matches = element.select(selector)
            if matches:
                return matches[0].get_text(separator=" ", strip=True)
        return ""

    def crawl_college(self, college_key: str):
        config = self.configs.get(college_key)
        if not config:
            print(f"Config not found for {college_key}")
            return []

        base_url = config['base_url']
        list_url = config['list_url']
        print(f"Crawling {config['name']} from {list_url}")
        
        # Retry mechanism for list page
        soup = None
        for attempt in range(3):
            try:
                headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36'}
                resp = requests.get(list_url, headers=headers, timeout=20)
                resp.raise_for_status()
                resp.encoding = resp.apparent_encoding
                soup = BeautifulSoup(resp.text, 'html.parser')
                break
            except Exception as e:
                print(f"Attempt {attempt+1} failed: {e}")
                time.sleep(3)
        
        if not soup:
            print(f"Failed to fetch list page after retries.")
            return []

        faculty_items = soup.select(config['list_item_selector'])
        print(f"Found {len(faculty_items)} potential faculty items.")
        
        results = []
        for item in faculty_items:
            name = self.extract_text(item, config['name_selector'])
            link_rel = self.extract_text(item, config['link_selector'])
            
            if not link_rel:
                continue
                
            full_link = urljoin(base_url, link_rel)
            
            # Visit profile
            try:
                print(f"  Fetching profile: {name} ({full_link})")
                p_resp = requests.get(full_link, timeout=10)
                p_resp.encoding = p_resp.apparent_encoding
                p_soup = BeautifulSoup(p_resp.text, 'html.parser')
                
                content_area = p_soup.select(config['content_selector'])
                bio_text = ""
                if content_area:
                    # Get all text from content area, separating block elements with newlines
                    bio_text = content_area[0].get_text(separator="\n", strip=True)
                
                results.append({
                    "name": name,
                    "college": config['name'],
                    "profile_url": full_link,
                    "bio_text": bio_text
                })
                time.sleep(1) 
            except Exception as e:
                print(f"  Error fetching profile {full_link}: {e}")
                
        return results

    def save_results(self, data: List[Dict], filename: str):
        import pandas as pd
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"Saved {len(df)} records to {filename}")

if __name__ == "__main__":
    # Example usage
    crawler = GenericCrawler("crawlers_config.json")
    # crawler.crawl_college("information_school") 
    print("Run specific college crawler manually or uncomment line above.")
