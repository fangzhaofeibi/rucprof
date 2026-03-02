
import pandas as pd
import glob
import os
import seaborn as sns
import matplotlib.pyplot as plt
from analysis import clean_institution_names

# Set font
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False 
sns.set_theme(style="whitegrid", font='SimHei')

def main():
    data_dir = "data"
    output_dir = "output/overall"
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Load all processed data
    all_files = glob.glob(os.path.join(data_dir, "*_processed.csv"))
    dfs = []
    
    for f in all_files:
        school_name = os.path.basename(f).replace("_processed.csv", "").replace("_school", "").title()
        df = pd.read_csv(f)
        df['School'] = school_name
        dfs.append(df)
        
    if not dfs:
        print("No processed data found.")
        return
        
    combined_df = pd.concat(dfs, ignore_index=True)
    print(f"Total Combined Profiles: {len(combined_df)}")
    
    # Clean names again just in case (though they should be clean from individual runs, 
    # but the cleaning logic is applied during plotting usually)
    for col in ['phd_inst', 'bachelor_inst', 'master_inst']:
        if col in combined_df.columns:
            combined_df = clean_institution_names(combined_df, col)
            
    # Save combined
    combined_df.to_csv(os.path.join(output_dir, "all_schools_combined.csv"), index=False, encoding='utf-8-sig')

    # 2. Charts
    
    # A. Top PhD Institutions Overall
    phd_counts = combined_df['phd_inst'].value_counts().head(15)
    plt.figure(figsize=(12, 8))
    sns.barplot(x=phd_counts.values, y=phd_counts.index, palette="viridis")
    plt.title("Top PhD Granting Institutions (All Schools)")
    plt.xlabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "overall_top_phd.png"))
    
    # B. RUC Alumni Rate by School
    # Calculate % of PhDs from RUC per school
    ruc_variants = ["RUC", "Renmin University of China", "中国人民大学"]
    
    school_stats = []
    for school in combined_df['School'].unique():
        sub = combined_df[combined_df['School'] == school]
        total = len(sub)
        phd_known = sub['phd_inst'].notna().sum()
        
        if phd_known > 0:
            ruc_phd = sub['phd_inst'].isin(ruc_variants).sum()
            rate = ruc_phd / phd_known
            school_stats.append({'School': school, 'RUC PhD Rate': rate, 'Type': 'PhD'})
            
        bachelor_known = sub['bachelor_inst'].notna().sum()
        if bachelor_known > 0:
            ruc_bach = sub['bachelor_inst'].isin(ruc_variants).sum()
            rate = ruc_bach / bachelor_known
            school_stats.append({'School': school, 'RUC Bachelor Rate': rate, 'Type': 'Bachelor'})
            
    stats_df = pd.DataFrame(school_stats)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=stats_df, x='School', y='RUC PhD Rate', palette='magma')
    plt.title("Percentage of Faculty with RUC PhD (Inbreeding Rate)")
    plt.ylim(0, 1)
    for p in plt.gca().patches:
        plt.gca().annotate(f'{p.get_height():.1%}', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 9), textcoords='offset points')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "inbreeding_rate_comparison.png"))

    # C. PhD Origin Heatmap (School vs Top Universities)
    # Get top 8 overall universities
    top_unis = combined_df['phd_inst'].value_counts().head(8).index.tolist()
    
    # Filter data to only these unis
    heatmap_data = combined_df[combined_df['phd_inst'].isin(top_unis)]
    
    # Crosstab
    ct = pd.crosstab(heatmap_data['School'], heatmap_data['phd_inst'])
    # Normalize by row (optional, but raw count is better for scale often)
    
    plt.figure(figsize=(10, 6))
    sns.heatmap(ct, annot=True, fmt='d', cmap="YlGnBu")
    plt.title("PhD Origin Distribution by School (Top 8 Univs)")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "phd_origin_heatmap.png"))

    print(f"Overall analysis complete in {output_dir}")

if __name__ == "__main__":
    main()
