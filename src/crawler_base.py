import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import time
from abc import ABC, abstractmethod
from urllib.parse import urljoin

class BaseCrawler(ABC):
    def __init__(self, base_url: str, college_name: str):
        self.base_url = base_url.rstrip('/')
        self.college_name = college_name
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Connection': 'keep-alive',
            'Referer': 'http://www.ruc.edu.cn/'
        }

    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        try:
            # Random delay before each request
            time.sleep(1)
            response = requests.get(url, headers=self.headers, timeout=15)
            response.raise_for_status()
            # Try to detect encoding
            if response.encoding == 'ISO-8859-1':
                response.encoding = response.apparent_encoding
            return BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None

    @abstractmethod
    def get_faculty_list_url(self) -> str:
        """Return the URL where the list of faculty is located."""
        pass

    @abstractmethod
    def parse_faculty_list(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """
        Parse the faculty list page and return a list of dictionaries.
        Each dictionary should contain at least: 'name', 'profile_url'.
        Optional: 'title', 'department'.
        """
        pass

    @abstractmethod
    def parse_profile_page(self, soup: BeautifulSoup) -> str:
        """
        Parse the profile page and return the bio text.
        """
        pass

    def run(self) -> List[Dict[str, str]]:
        print(f"Starting crawl for {self.college_name}...")
        results = []
        
        list_url = self.get_faculty_list_url()
        print(f"Fetching faculty list from: {list_url}")
        
        soup = self.fetch_page(list_url)
        if not soup:
            return results

        faculty_links = self.parse_faculty_list(soup)
        print(f"Found {len(faculty_links)} faculty members.")

        for faculty in faculty_links:
            profile_url = faculty.get('profile_url')
            if not profile_url:
                continue
            
            # Absolute URL handling
            if not profile_url.startswith('http'):
                profile_url = urljoin(self.base_url, profile_url)
                
            print(f"Processing profile: {faculty.get('name', 'Unknown')} - {profile_url}")
            profile_soup = self.fetch_page(profile_url)
            
            if profile_soup:
                bio_text = self.parse_profile_page(profile_soup)
                faculty['bio_text'] = bio_text
                faculty['college'] = self.college_name
                results.append(faculty)
            
            time.sleep(1) # Be polite

        return results
