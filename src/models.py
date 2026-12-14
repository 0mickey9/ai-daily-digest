from dataclasses import dataclass
from datetime import datetime

@dataclass
class Activity:
    id : str
    source : str
    repository : str
    title : str
    description : str
    author : str
    merged_at : datetime
    url : str

    def get_text(self):
        return f'{self.title} {self.description}'

@dataclass
class UserProfile:
    username : str
    role : str
    responsibilities : str
    repositories : list[str]

    def get_text(self):
        return f'{self.role} {self.responsibilities}'