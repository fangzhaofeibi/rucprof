
import requests
from bs4 import BeautifulSoup

urls = [
    "http://econ.ruc.edu.cn/",
    "http://econ.ruc.edu.cn/szdw/js/index.htm", # guess
    "http://econ.ruc.edu.cn/jszy/index.htm",
    "http://law.ruc.edu.cn/",
    "http://law.ruc.edu.cn/sz/jslist/index.htm",
    "http://jcr.ruc.edu.cn/", # Journalism
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

for u in urls:
    try:
        print(f"Checking {u}...")
        resp = requests.get(u, headers=headers, timeout=5)
        resp.encoding = resp.apparent_encoding
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, 'html.parser')
            print(f"  Title: {soup.title.string.strip() if soup.title else 'No Title'}")
            print(f"  Links: {len(soup.find_all('a'))}")
            # Check for faculty keywords
            if "师资" in resp.text or "教授" in resp.text:
                print("  -> Contains faculty keywords")
        else:
            print(f"  Status: {resp.status_code}")
    except Exception as e:
        print(f"  Error: {e}")
