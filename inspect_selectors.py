
import requests
from bs4 import BeautifulSoup
import sys

def inspect(url):
    print(f"Inspecting {url}...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        # Handle redirects manually or let requests do it? requests usually follows.
        # But RUC ones are JS redirects which requests won't follow.
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = resp.apparent_encoding
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        # Heuristic: Find a container with many links
        # Or look for known faculty names? No, I don't know them.
        # Look for the main list container.
        
        print(f"Page Title: {soup.title.string if soup.title else 'No Title'}")
        
        # Find all links
        links = soup.find_all('a')
        useful_links = [a for a in links if len(a.get_text(strip=True)) > 1 and len(a.get_text(strip=True)) < 5] # Names are usually 2-4 chars
        
        print("\nPossible Faculty Links:")
        for i, a in enumerate(useful_links[:10]):
            parent = a.find_parent()
            grandparent = parent.find_parent() if parent else None
            
            p_cls = parent.get('class') if parent else 'NoClass'
            gp_cls = grandparent.get('class') if grandparent else 'NoClass'
            
            print(f"{i}. Text: {a.get_text(strip=True)}")
            print(f"   Href: {a.get('href')}")
            print(f"   Parent: <{parent.name} class={p_cls}>")
            print(f"   Grandparent: <{grandparent.name} class={gp_cls}>")
            print("-" * 20)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect(sys.argv[1])
