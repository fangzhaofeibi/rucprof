import pandas as pd
import os

def generate_markdown_report(csv_path, output_path="output/report.md"):
    if not os.path.exists(csv_path):
        print(f"Data file {csv_path} not found.")
        return

    df = pd.read_csv(csv_path)
    
    total_profs = len(df)
    phd_counts = df['phd_inst'].value_counts().head(10) if 'phd_inst' in df.columns else pd.Series()
    bach_counts = df['bachelor_inst'].value_counts().head(10) if 'bachelor_inst' in df.columns else pd.Series()
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Professor Education Background Analysis Report\n\n")
        f.write(f"**Total Data Points:** {total_profs}\n\n")
        
        f.write("## Top 10 PhD Institutions\n")
        f.write("| Institution | Count |\n")
        f.write("|---|---|\n")
        for inst, count in phd_counts.items():
            f.write(f"| {inst} | {count} |\n")
        f.write("\n")
        
        f.write("## Top 10 Bachelor Institutions\n")
        f.write("| Institution | Count |\n")
        f.write("|---|---|\n")
        for inst, count in bach_counts.items():
            f.write(f"| {inst} | {count} |\n")
        f.write("\n")
        
        if 'title' in df.columns:
            f.write("## Title Distribution\n")
            title_counts = df['title'].value_counts()
            for title, count in title_counts.items():
                f.write(f"- {title}: {count}\n")

    print(f"Report generated at {output_path}")

if __name__ == "__main__":
    generate_markdown_report("data/processed_info.csv")
