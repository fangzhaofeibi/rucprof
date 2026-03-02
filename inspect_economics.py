
import requests
from bs4 import BeautifulSoup

list_url = "http://law.ruc.edu.cn/home/sz/1/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

try:
    print(f"Checking {list_url}")
    resp = requests.get(list_url, headers=headers, timeout=10)
    resp.encoding = resp.apparent_encoding
    
    if resp.status_code == 200:
        resp.encoding = 'gbk' # Try GBK explicitly
        # If GBK fails, try 'utf-8', 'gb18030'
        
        soup = BeautifulSoup(resp.text, 'html.parser')
        print(f"Title: {soup.title.string.strip() if soup.title else 'No Title'}")
        
        # Look for faculty
        # Usually list of names
        for a in soup.find_all('a', href=True):
            href = a['href']
            text = a.get_text(strip=True)
            # if len(text) in [2,3,4] and href starts with /home/something
            # or check if href contains "teacher" or "js" or "sz"
            if len(text) > 1:
                if "/home/" in href:
                    print(f"Link: {text} -> {href}")
                
    else:
        print(f"Status: {resp.status_code}")
except Exception as e:
    print(f"Error: {e}")
