
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
import re
from urllib.parse import urljoin

list_url = "http://sf.ruc.edu.cn/xzyj/szdw/zzjs/axm/qb/index.htm"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Connection': 'keep-alive',
}

def get_soup(url, depth=0):
    if depth > 5:
        print(f"Max redirect depth reached for {url}")
        return None
        
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = resp.apparent_encoding
        if resp.status_code == 200:
            # Check for JS redirect
            # Pattern: <script>window.location.href='index.htm';</script>
            redirect_match = re.search(r"window\.location\.href='([^']+)';", resp.text)
            if redirect_match:
                new_path = redirect_match.group(1)
                new_url = urljoin(url, new_path)
                print(f"  Follow JS Redirect: {new_path}")
                return get_soup(new_url, depth+1)
            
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

    raw_profs = []
    seen_urls = set()

    for a in soup.find_all('a', href=True):
        href = a['href']
        text = a.get_text(strip=True)
        if len(text) < 2: continue
        
        if "jszy" in href and "szdw" not in href:
            full_url = urljoin(list_url, href)
            # Remove existing params or handle nicely
            # Usually the URL is clean.
            
            if full_url not in seen_urls:
                seen_urls.add(full_url)
                
                # Cleanup name: remove titles
                match = re.search(r'(.+?)(职称|职务|邮箱|办公电话)', text)
                clean_name = match.group(1).strip() if match else text.strip()
                
                raw_profs.append({'name': clean_name, 'url': full_url})
                print(f"Found Prof: {clean_name}")

    print(f"Total Unique Profiles found: {len(raw_profs)}")
    
    results = []
    
    for i, p in enumerate(raw_profs):
        print(f"Processing {i+1}/{len(raw_profs)}: {p['name']}...")
        sub_soup = get_soup(p['url'])
        
        bio = ""
        if sub_soup:
            content_selectors = ['.article-content', '.content-main', '.entry-content', 'div.content', '#vsb_content', '.article']
            content_div = None
            for sel in content_selectors:
                content_div = sub_soup.select_one(sel)
                if content_div: 
                    bio = content_div.get_text(separator='\n', strip=True)
                    break
            
            if not bio:
                # If no specific div, get body text but exclude scripts/styles
                for script in sub_soup(["script", "style"]):
                    script.extract()
                bio = sub_soup.get_text(separator='\n', strip=True)
        
        results.append({
            'name': p['name'],
            'url': p['url'],
            'bio': bio[:6000]
        })
        
        if (i+1) % 5 == 0:
             pd.DataFrame(results).to_csv('data/finance_school_raw.csv', index=False, encoding='utf-8-sig')
             print(f"Saved checkpoint...")
             
        time.sleep(0.5)

    if results:
        os.makedirs('data', exist_ok=True)
        final_df = pd.DataFrame(results)
        final_df.to_csv('data/finance_school_raw.csv', index=False, encoding='utf-8-sig')
        print(f"Done. Saved {len(results)} profiles to data/finance_school_raw.csv")
    else:
        print("No profiles scraped.")

if __name__ == "__main__":
    main()
