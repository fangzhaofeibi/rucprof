
import requests
from bs4 import BeautifulSoup
import time

urls = [
    "http://sf.ruc.edu.cn/xzyj/szdw/zzjs/axm/qb/index.htm",
    "http://info.ruc.edu.cn/szdw/",
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

for u in urls:
    try:
        print(f"Trying {u}...")
        resp = requests.get(u, headers=headers, timeout=5, allow_redirects=True)
        resp.encoding = resp.apparent_encoding
        print(f"  Status: {resp.status_code}")
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, 'html.parser')
            title = soup.title.string.strip() if soup.title else "No Title"
            print(f"  Title: {title}")
            print(f"  Len: {len(resp.text)}")
            if len(resp.text) < 2000:
                print(f"  Body: {resp.text[:200]}")
            else:
                 # Look for professor links
                 links = soup.select("a[href]")
                 prof_links = [l for l in links if "jszy" in l['href'] or "teacher" in l['href'] or "szdw" in l['href']]
                 print(f"  Potential Prof Links: {len(prof_links)}")
    except Exception as e:
        print(f"  Error: {e}")
    time.sleep(1)
