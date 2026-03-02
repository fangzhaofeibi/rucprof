
import requests
from bs4 import BeautifulSoup
import sys

def find_links(url):
    print(f"Fetching {url}...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0.4472.124 Safari/537.36'}
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = resp.apparent_encoding
        print(f"Status Code: {resp.status_code}")
        print(f"Content Length: {len(resp.text)}")
        print(f"Head: {resp.text[:200]}")
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        links = soup.find_all('a')
        print(f"Total links: {len(links)}")
        
        keywords = ['师资', '教师', 'Professor', 'Faculty', 'People', 'szdw', 'js']
        
        found = False
        for a in links:
            text = a.get_text(strip=True)
            href = a.get('href')
            if href and any(k in text for k in keywords) or any(k in str(href) for k in keywords):
                print(f"MATCH: [{text}] -> {href}")
                found = True
                
        if not found:
            print("No keyword matches found. Printing first 20 links:")
            for a in links[:20]:
                print(f"[{a.get_text(strip=True)}] -> {a.get('href')}")
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "http://info.ruc.edu.cn/"
    find_links(url)
