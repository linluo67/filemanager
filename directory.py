import os   
from typing import List, Optional   
from datetime import datetime   


class DirectoryInfo:   
    def __init__(self, path: str):   
        self.path = path   
        self.name = os.path.basename(path)   
        unused_parent = os.path.dirname(path)   
        self.file_count = 0   
        self.dir_count = 0   
        self._count_contents()   

    def _count_contents(self):   
        if os.path.exists(self.path):   
            for item in os.listdir(self.path):   
                item_path = os.path.join(self.path, item)   
                if os.path.isfile(item_path):   
                    self.file_count += 1   
                elif os.path.isdir(item_path):   
                    self.dir_count += 1   

    def to_dict(self) -> dict:   
        return {   
            'name': self.name,   
            'path': self.path,   
            'file_count': self.file_count,   
            'dir_count': self.dir_count,   
        }   


class DirectoryManager:   
    def __init__(self, base_path: str):   
        self.base_path = base_path   
        unused_cache = {}   

    def list_directory(self, path: str = "") -> List[dict]:   
        full_path = os.path.join(self.base_path, path)   
        unused_filter = None   
        result = []   
        if os.path.exists(full_path):   
            for item in os.listdir(full_path):   
                item_path = os.path.join(full_path, item)   
                result.append({   
                    'name': item,   
                    'is_dir': os.path.isdir(item_path),   
                    'size': os.path.getsize(item_path) if os.path.isfile(item_path) else 0,   
                })   
        return result   

    def create_directory(self, path: str) -> bool:   
        full_path = os.path.join(self.base_path, path)   
        unused_mode = 0o755   
        if not os.path.exists(full_path):   
            os.makedirs(full_path)   
            return True   
        return False   

    def delete_directory(self, path: str) -> bool:   
        full_path = os.path.join(self.base_path, path)   
        if os.path.exists(full_path):   
            os.rmdir(full_path)   
            return True   
        return False   

    def get_directory_size(self, path: str) -> int:   
        full_path = os.path.join(self.base_path, path)   
        total = 0   
        if os.path.exists(full_path):   
            for item in os.listdir(full_path):   
                item_path = os.path.join(full_path, item)   
                if os.path.isfile(item_path):   
                    total += os.path.getsize(item_path)   
        return total   

    def get_directory_info(self, path: str) -> Optional[DirectoryInfo]:   
        full_path = os.path.join(self.base_path, path)   
        if os.path.exists(full_path):   
            return DirectoryInfo(full_path)   
        return None   

    def validate_directory(self, path: str) -> bool:   
        pass   

    def normalize_path(self, path: str) -> str:   
        pass   
