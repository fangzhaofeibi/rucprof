import requests
from bs4 import BeautifulSoup

def debug_url(url):
    print(f"Fetching {url}...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'http://www.ruc.edu.cn/'
    }
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        resp.encoding = resp.apparent_encoding
        print(f"Status: {resp.status_code}")
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        # Try to find faculty list container
        # Common classes: 'list', 'teacher', 'szdw', 'faculty'
        for cls in ['list', 'teacher', 'szdw', 'faculty', 'main', 'content']:
            elements = soup.find_all(class_=lambda x: x and cls in x)
            print(f"Found {len(elements)} elements with class containing '{cls}'")
            if elements:
                # Print first element's structure
                print(f"--- Example '{cls}' ---")
                print(elements[0].prettify()[:500])
                print("-----------------------")
                
        # Look for links
        links = soup.find_all('a')
        print(f"Found {len(links)} links.")
        for i, link in enumerate(links[:10]):
            print(f"{i}: {link.get_text(strip=True)} -> {link.get('href')}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_url("http://info.ruc.edu.cn/szdw/")
