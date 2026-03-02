import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# Set font to SimHei to support Chinese characters
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False 
sns.set_theme(style="whitegrid", font='SimHei')

def load_data(filepath: str) -> pd.DataFrame:
    if not os.path.exists(filepath):
        print(f"File {filepath} not found.")
        return pd.DataFrame()
    return pd.read_csv(filepath)

def clean_institution_names(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """
    Standardize institution names to abbreviations (e.g., PKU, THU, RUC).
    Also renames columns to match desired aesthetics.
    """
    replacements = {
        # RUC
        "Renmin University of China": "RUC",
        "Renmin University": "RUC",
        "中国人民大学": "RUC",
        "人大": "RUC",
        
        # PKU
        "Peking University": "PKU",
        "Beijing University": "PKU",
        "北京大学": "PKU",
        "北大": "PKU",
        
        # THU
        "Tsinghua University": "THU",
        "Tsinghua": "THU",
        "清华大学": "THU",
        "清华": "THU",
        
        # Other Chinese
        "Chinese Academy of Sciences": "CAS",
        "中国科学院": "CAS",
        "中科院": "CAS",
        "中国社会科学院": "CASS",
        "Chinese Academy of Social Sciences": "CASS",
        "社科院": "CASS",
        
        "Fudan University": "Fudan",
        "复旦大学": "Fudan",
        "Shanghai Jiao Tong University": "SJTU",
        "上海交通大学": "SJTU",
        "Zhejiang University": "ZJU",
        "浙江大学": "ZJU",
        "Nanjing University": "NJU",
        "南京大学": "NJU",
        "University of Science and Technology of China": "USTC",
        "中国科学技术大学": "USTC",
        "Wuhan University": "WHU",
        "武汉大学": "WHU",
        "Nankai University": "NKU",
        "南开大学": "NKU",
        "Sun Yat-sen University": "SYSU",
        "中山大学": "SYSU",
        "Xiamen University": "XMU",
        "厦门大学": "XMU",
        "Beihang University": "BUAA",
        "Beijing University of Aeronautics and Astronautics": "BUAA",
        "北京航空航天大学": "BUAA",
        "Beijing Normal University": "BNU",
        "北京师范大学": "BNU",
        "Central University of Finance and Economics": "CUFE",
        "中央财经大学": "CUFE",
        "University of International Business and Economics": "UIBE",
        "对外经济贸易大学": "UIBE",
        
        # US/UK
        "Harvard University": "Harvard",
        "哈佛大学": "Harvard",
        "Yale University": "Yale",
        "耶鲁大学": "Yale",
        "Columbia University": "Columbia",
        "哥伦比亚大学": "Columbia",
        "University of Pennsylvania": "UPenn",
        "宾夕法尼亚大学": "UPenn",
        "Stanford University": "Stanford",
        "斯坦福大学": "Stanford",
        "University of Chicago": "UChicago",
        "芝加哥大学": "UChicago",
        "Cambridge University": "Cambridge",
        "University of Cambridge": "Cambridge",
        "剑桥大学": "Cambridge",
    }
    
    def map_name(name):
        if pd.isna(name): return name
        name = str(name).strip()
        
        # Exact or partial match check
        # Prioritize exact first
        if name in replacements:
            return replacements[name]
        
        # Check partial
        for k, v in replacements.items():
            if k in name: 
                return v
        
        # Heuristics for University of ...
        if "University of California, " in name:
            # e.g., University of California, Berkeley -> UC Berkeley
            # Just grab last part?
            campus = name.split(",")[-1].strip()
            return f"UC {campus}"
        elif "University of California" in name:
             return "UC System"
            
        return name

    df[col] = df[col].apply(map_name)
    return df

def plot_top_institutions(df: pd.DataFrame, col: str, title: str, output_path: str = None):
    """
    Plots the top N institutions for a given column (e.g. phd_inst).
    """
    if col not in df.columns:
        print(f"Column {col} not found in dataframe.")
        return
        
    counts = df[col].value_counts().head(15)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts.values, y=counts.index, palette="viridis")
    plt.title(title)
    plt.xlabel("Number of Professors")
    plt.ylabel("Institution")
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path)
        print(f"Plot saved to {output_path}")
    else:
        plt.show()

def plot_own_school_rate(df: pd.DataFrame, output_dir: str):
    """
    Plots the percentage of professors who graduated from RUC (Bachelor & PhD).
    """
    ruc_names = ["Renmin University of China", "中国人民大学", "RUC"]
    
    stats = []
    for col, label in [('bachelor_inst', 'Bachelor'), ('phd_inst', 'PhD')]:
        if col in df.columns:
            total = df[col].notna().sum()
            ruc_count = df[col].isin(ruc_names).sum()
            if total > 0:
                stats.append({'Degree': label, 'Rate': ruc_count / total, 'Count': ruc_count, 'Total': total})
    
    if not stats:
        return
        
    stats_df = pd.DataFrame(stats)
    
    plt.figure(figsize=(6, 6))
    ax = sns.barplot(data=stats_df, x='Degree', y='Rate', palette='pastel')
    plt.title("Proportion of RUC Alumni")
    plt.ylabel("Percentage")
    plt.ylim(0, 1)
    
    # Add percentage labels
    for p in ax.patches:
        ax.annotate(f'{p.get_height():.1%}', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 9), textcoords='offset points')
                    
    plt.tight_layout()
    plt.savefig(f"{output_dir}/ruc_alumni_rate.png")
    print(f"Plot saved to {output_dir}/ruc_alumni_rate.png")

def plot_comprehensive_analysis(csv_path: str, output_dir: str = "output"):
    df = load_data(csv_path)
    if df.empty:
        return
        
    # Standard cleaning
    for col in ['bachelor_inst', 'master_inst', 'phd_inst']:
        if col in df.columns:
            df = clean_institution_names(df, col)
            
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Top PhD Institutions
    plot_top_institutions(df, 'phd_inst', 'Top PhD Granting Institutions', f"{output_dir}/phd_dist.png")
    
    # 2. Top Bachelor Institutions
    plot_top_institutions(df, 'bachelor_inst', 'Top Bachelor Granting Institutions', f"{output_dir}/bachelor_dist.png")
    
    # 3. Own School Rate
    plot_own_school_rate(df, output_dir)
    
    # 4. Professor Title Distribution (Pie Chart)
    if 'title' in df.columns:
        plt.figure(figsize=(8, 8))
        df['title'].value_counts().plot.pie(autopct='%1.1f%%', startangle=90, cmap='Set3')
        plt.title("Professor Title Distribution")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(f"{output_dir}/title_dist.png")

    # Print summary stats
    print("\nSummary Statistics:")
    print(f"Total Profiles: {len(df)}")
    print(f"Profiles with PhD Info: {df['phd_inst'].notna().sum()}")

def analyze_college(csv_path: str, output_dir: str = "output"):
    # Infer college name from filename
    filename = os.path.basename(csv_path)
    college_name = filename.replace("_processed.csv", "").replace("_raw.csv", "")
    final_output_dir = os.path.join(output_dir, college_name)
    os.makedirs(final_output_dir, exist_ok=True)
    
    print(f"Analyzing {college_name} logic to {final_output_dir}...")
    plot_comprehensive_analysis(csv_path, final_output_dir)

