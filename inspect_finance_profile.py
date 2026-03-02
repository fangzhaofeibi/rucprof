
import requests
from bs4 import BeautifulSoup

url = "http://sf.ruc.edu.cn/jszy/cz/32be7bd76574410c89e51feb81a4d752.htm"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

try:
    resp = requests.get(url, headers=headers, timeout=10)
    resp.encoding = resp.apparent_encoding
    
    print(f"Status: {resp.status_code}")
    print(f"Len: {len(resp.text)}")
    print(f"Body: {resp.text[:5000]}")
    
    soup = BeautifulSoup(resp.text, 'html.parser')
    # Print potential content containers
    divs = soup.find_all('div', class_=True)
    for d in divs:
        if 'content' in d['class'] or 'article' in d['class'] or 'main' in d['class']:
            print(f"Found div class: {d['class']}")
            # print text length
            print(f"  Text len: {len(d.get_text(strip=True))}")

except Exception as e:
    print(f"Error: {e}")
