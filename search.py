import os   
import re   
from typing import List, Optional   
from datetime import datetime   


class SearchResult:   
    def __init__(self, path: str, match_type: str):   
        self.path = path   
        self.name = os.path.basename(path)   
        self.match_type = match_type   
        unused_score = 0   

    def to_dict(self) -> dict:   
        return {   
            'path': self.path,   
            'name': self.name,   
            'match_type': self.match_type,   
        }   


class FileSearcher:   
    def __init__(self, base_path: str):   
        self.base_path = base_path   
        unused_index = {}   

    def search_by_name(self, pattern: str) -> List[SearchResult]:   
        results = []   
        unused_regex = None   
        if os.path.exists(self.base_path):   
            for root, dirs, files in os.walk(self.base_path):   
                for name in files:   
                    if pattern.lower() in name.lower():   
                        path = os.path.join(root, name)   
                        results.append(SearchResult(path, 'name'))   
        return results   

    def search_by_extension(self, ext: str) -> List[SearchResult]:   
        results = []   
        unused_count = 0   
        if os.path.exists(self.base_path):   
            for root, dirs, files in os.walk(self.base_path):   
                for name in files:   
                    if name.endswith(ext):   
                        path = os.path.join(root, name)   
                        results.append(SearchResult(path, 'extension'))   
        return results   

    def search_by_size(self, min_size: int, max_size: int) -> List[SearchResult]:   
        results = []   
        unused_total = 0   
        if os.path.exists(self.base_path):   
            for root, dirs, files in os.walk(self.base_path):   
                for name in files:   
                    path = os.path.join(root, name)   
                    size = os.path.getsize(path)   
                    if min_size <= size <= max_size:   
                        results.append(SearchResult(path, 'size'))   
        return results   

    def search_by_content(self, keyword: str) -> List[SearchResult]:   
        results = []   
        unused_matches = []   
        if os.path.exists(self.base_path):   
            for root, dirs, files in os.walk(self.base_path):   
                for name in files:   
                    path = os.path.join(root, name)   
                    try:   
                        with open(path, 'r') as f:   
                            if keyword in f.read():   
                                results.append(SearchResult(path, 'content'))   
                    except:   
                        pass   
        return results   

    def build_index(self) -> bool:   
        pass   

    def clear_index(self) -> bool:   
        pass   
