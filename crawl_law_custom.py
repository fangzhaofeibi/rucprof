
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
import re
from urllib.parse import urljoin

list_url = "http://law.ruc.edu.cn/home/sz/1/"
base_url = "http://law.ruc.edu.cn"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

def get_soup(url):
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        # Handle encoding
        # Try to detect or force GBK for law school
        resp.encoding = 'gbk' 
        if resp.status_code == 200:
            return BeautifulSoup(resp.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
    return None

def main():
    print(f"Fetching list from {list_url}")
    soup = get_soup(list_url)
    if not soup:
        print("Failed to get list page.")
        return

    # Find Profs
    profs = []
    seen_urls = set()
    
    # Links are like /home/sz/s/?id=355
    for a in soup.find_all('a', href=True):
        href = a['href']
        text = a.get_text(strip=True)
        
        if "/home/sz/s/?id=" in href and len(text) > 1:
            full_url = urljoin(base_url, href)
            if full_url not in seen_urls:
                seen_urls.add(full_url)
                profs.append({'name': text, 'url': full_url})
                print(f"Found Prof: {text}")

    print(f"Total Unique Profiles found: {len(profs)}")
    
    results = []
    for i, p in enumerate(profs):
        print(f"Processing {i+1}/{len(profs)}: {p['name']}...")
        sub_soup = get_soup(p['url'])
        
        bio = ""
        if sub_soup:
            # Inspection of profile page needed?
            # Usually .article-content or similar.
            # Let's dump all text for now, but remove scripts
            for script in sub_soup(["script", "style"]):
                 script.extract()
            
            # Try to find specific container
            # Often 'content' id or class
            # Based on common structures, or just get body
            container = sub_soup.find('div', class_='content') or sub_soup.find('div', class_='article')
            if container:
                bio = container.get_text(separator='\n', strip=True)
            else:
                bio = sub_soup.get_text(separator='\n', strip=True)
        
        results.append({
            'name': p['name'],
            'url': p['url'],
            'bio': bio[:8000]
        })
        
        if (i+1) % 10 == 0:
             pd.DataFrame(results).to_csv('data/law_school_raw.csv', index=False, encoding='utf-8-sig')
             print(f"Saved checkpoint...")
             
        time.sleep(0.3)

    if results:
        os.makedirs('data', exist_ok=True)
        final_df = pd.DataFrame(results)
        final_df.to_csv('data/law_school_raw.csv', index=False, encoding='utf-8-sig')
        print(f"Done. Saved {len(results)} profiles to data/law_school_raw.csv")

if __name__ == "__main__":
    main()
