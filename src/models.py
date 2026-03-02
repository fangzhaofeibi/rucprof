from dataclasses import dataclass
from typing import Optional, List

@dataclass
class ProfessorProfile:
    name: str # 姓名
    title: str # 职称 (教授/副教授/讲师)
    college: str # 学院
    department: Optional[str] = None # 系/所
    research_interests: Optional[str] = None # 研究领域
    
    bachelor_inst: Optional[str] = None # 本科毕业院校
    master_inst: Optional[str] = None # 硕士毕业院校
    phd_inst: Optional[str] = None # 博士毕业院校
    
    bio_text: Optional[str] = None # 个人简介原文
    profile_url: Optional[str] = None # 个人主页链接
    
    def to_dict(self):
        return {
            "name": self.name,
            "title": self.title,
            "college": self.college,
            "department": self.department,
            "research_interests": self.research_interests,
            "bachelor_inst": self.bachelor_inst,
            "master_inst": self.master_inst,
            "phd_inst": self.phd_inst,
            "profile_url": self.profile_url,
            "bio_text": self.bio_text # Optional to save space
        }
