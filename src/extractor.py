
import os
import json
import re
from typing import Dict, Any, Optional
import requests

def extract_info_mock(text: str) -> Dict[str, Any]:
    """
    Mock extraction for testing purposes when no API key is available.
    """
    info = {
        "title": "Unknown",
        "bachelor_inst": None, 
        "master_inst": None,
        "phd_inst": None
    }
    
    # Title
    if "教授" in text:
        info["title"] = "Professor"
        if "副教授" in text:
            info["title"] = "Associate Professor"
        elif "助理教授" in text or "Assistant Professor" in text:
            info["title"] = "Assistant Professor"
        elif "及教授" in text or "获得教授" in text: # avoid false positives
            pass
    elif "讲师" in text or "Lecturer" in text:
        info["title"] = "Lecturer"

    # Helper function for extraction
    def find_institution(keywords, text):
        pattern = "|".join(keywords)
        
        # 1. "graduated from X with degree Y"
        # 毕业于(Inst)...(Degree) OR (Degree)毕业于(Inst)
        # Regex must account for varying whitespace and delimiters
        
        # Look for "PhD from X University"
        # Or "博士毕业于X大学"
        
        # Try simplified search: Look for lines containing both keyword and "University"/"大学"
        # Split into lines
        lines = text.split('\n')
        # Also split by period if English
        sentences = re.split(r'[。\n]', text)
        
        candidates = []
        
        for sent in sentences:
            sent = sent.strip()
            if not sent: continue
            
            # Check if degree keyword present
            if re.search(pattern, sent, re.IGNORECASE):
                # Extract university name
                uni_match = re.search(r"([^，,。：:\d]+?(大学|学院|研究所|University|College|Institute|School))", sent, re.IGNORECASE)
                if uni_match:
                    candidates.append(uni_match.group(1).strip())
                    
        # Filter candidates slightly?
        # Prioritize ones near "毕业" or "获"
        for cand in candidates:
             # Basic filter: not too long
             if len(cand) < 50:
                 return cand
                 
        return None

    info['bachelor_inst'] = find_institution(['本科', '学士', 'Bachelor', 'B.S.', 'B.A.', 'BS', 'BA'], text)
    info['master_inst'] = find_institution(['硕士', 'Master', 'M.S.', 'M.A.', 'MBA', 'MS', 'MA'], text)
    info['phd_inst'] = find_institution(['博士', 'PhD', 'Ph.D.', 'Doctor'], text)

    return info

def extract_profile_data(bio_text: str, use_llm: bool = False) -> Dict[str, Any]:
    # Prioritize mock for speed and no-cost in this demo unless configured
    return extract_info_mock(bio_text)
