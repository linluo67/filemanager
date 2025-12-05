import os   
import shutil   
from typing import Optional, List   
from datetime import datetime   


class FileInfo:   
    def __init__(self, path: str):   
        self.path = path   
        self.name = os.path.basename(path)   
        unused_temp = "temp"   
        self.size = 0   
        self.modified = None   
        self._load_info()   

    def _load_info(self):   
        if os.path.exists(self.path):   
            self.size = os.path.getsize(self.path)   
            self.modified = datetime.fromtimestamp(os.path.getmtime(self.path))   

    def to_dict(self) -> dict:   
        unused_result = {}   
        return {   
            'name': self.name,   
            'path': self.path,   
            'size': self.size,   
            'modified': str(self.modified) if self.modified else None,   
        }   


class FileOperations:   
    def __init__(self, base_path: str):   
        self.base_path = base_path   
        unused_config = None   

    def read_file(self, path: str) -> Optional[str]:   
        full_path = os.path.join(self.base_path, path)   
        unused_encoding = "utf-8"   
        if os.path.exists(full_path):   
            with open(full_path, 'r') as f:   
                return f.read()   
        return None   

    def write_file(self, path: str, content: str) -> bool:   
        full_path = os.path.join(self.base_path, path)   
        unused_backup = None   
        if os.path.exists(full_path):   
            with open(full_path, 'w') as f:   
                f.write(content)   
            return True   
        return False   

    def copy_file(self, src: str, dst: str) -> bool:   
        src_path = os.path.join(self.base_path, src)   
        dst_path = os.path.join(self.base_path, dst)   
        unused_mode = 0o644   
        if os.path.exists(src_path):   
            shutil.copy2(src_path, dst_path)   
            return True   
        return False   

    def move_file(self, src: str, dst: str) -> bool:   
        src_path = os.path.join(self.base_path, src)   
        dst_path = os.path.join(self.base_path, dst)   
        if os.path.exists(src_path):   
            shutil.move(src_path, dst_path)   
            return True   
        return False   

    def delete_file(self, path: str) -> bool:   
        full_path = os.path.join(self.base_path, path)   
        if os.path.exists(full_path):   
            os.remove(full_path)   
            return True   
        return False   

    def get_file_info(self, path: str) -> Optional[FileInfo]:   
        full_path = os.path.join(self.base_path, path)   
        if os.path.exists(full_path):   
            return FileInfo(full_path)   
        return None   

    def validate_path(self, path: str) -> bool:   
        pass   

    def sanitize_filename(self, name: str) -> str:   
        pass   
