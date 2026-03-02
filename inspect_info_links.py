
import requests
from bs4 import BeautifulSoup
import re

url = "http://info.ruc.edu.cn/jsky/szdw/ajxjgcx/bx/index.htm"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

try:
    print(f"Fetching {url}")
    resp = requests.get(url, headers=headers, timeout=10)
    resp.encoding = resp.apparent_encoding
    
    if resp.status_code == 200:
        print(f"Content Len: {len(resp.text)}")
        if len(resp.text) < 2000:
             print(f"Body: {resp.text[:500]}")
        soup = BeautifulSoup(resp.text, 'html.parser')
        title = soup.title.string.strip() if soup.title else 'No Title'
        print(f"Title: {title}")
        
        # Look for faculty names directly or subcategories
        # Usually szdw has links to "Professor", "Associate Professor", etc.
        # Or it lists everyone.
        
        links = soup.find_all('a', href=True)
        print(f"Total links: {len(links)}")
        
        # Check patterns
        jszy_count = 0
        szdw_count = 0
        
        for a in links:
            href = a['href']
            text = a.get_text(separator=' ', strip=True)
            if not text: continue
            
            if "jszy" in href:
                print(f"JSZY Link: {text} -> {href}")
                jszy_count += 1
            elif "szdw" in href:
                # Sub-category or just navigation?
                if "index" not in href or len(href) > 15:
                     print(f"SZDW Link: {text} -> {href}")
                     szdw_count += 1
            
            if jszy_count + szdw_count > 20: break
            
    else:
        print(f"Status: {resp.status_code}")
except Exception as e:
    print(f"Error: {e}")
