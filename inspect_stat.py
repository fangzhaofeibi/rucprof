
import requests
from bs4 import BeautifulSoup

url = "http://stat.ruc.edu.cn/szdw/zzjs/axx/index.htm"
headers = {'User-Agent': 'Mozilla/5.0'}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print("--- Searching for list items ---")
# Look for a known professor name to find the container
target = soup.find('a', string=lambda t: t and '甄峰' in t) or soup.find(string=lambda t: t and '甄峰' in t)
if target:
    print(f"Found match: {target}")
    if target.name != 'a' and target.parent.name == 'a':
        target = target.parent
    
    parent = target.find_parent('li') or target.find_parent('div', class_=lambda x: x and ('item' in x or 'list' in x))
    if parent:
        print("--- Parent Element ---")
        print(parent.prettify()[:1000])
        print("--- Container Class ---")
        print(parent.parent.get('class'))
    else:
        print("Could not find suitable parent li/div")
