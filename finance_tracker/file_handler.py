import json, csv, shutil, tempfile
from pathlib import Path
from datetime import datetime

class FileOperationError(Exception): pass

def ensure_data_dirs(base_dir: str) -> None:
    try:
        b = Path(base_dir)
        (b / "data").mkdir(parents=True, exist_ok=True)
        (b / "data" / "backup").mkdir(parents=True, exist_ok=True)
        (b / "data" / "exports").mkdir(parents=True, exist_ok=True)
    except OSError as e: raise FileOperationError(e)

def save_expenses_json(path: str, expense_manager) -> None:
    path_obj = Path(path)
    try:
        path_obj.parent.mkdir(parents=True, exist_ok=True)
        data = expense_manager.to_dict_list()
        with tempfile.NamedTemporaryFile(mode='w', dir=path_obj.parent, delete=False, encoding='utf-8') as f:
            json.dump(data, f, indent=4)
            temp_path = f.name
        shutil.move(temp_path, path_obj)
    except Exception as e: raise FileOperationError(e)

def load_expenses_json(path: str) -> list:
    path_obj = Path(path)
    if not path_obj.exists(): return []
    try:
        with open(path_obj, 'r', encoding='utf-8') as f: return json.load(f)
    except Exception as e: raise FileOperationError(e)

def backup_file(path: str, backup_dir: str) -> Path:
    path_obj, backup_dir_obj = Path(path), Path(backup_dir)
    if not path_obj.exists(): raise FileOperationError("No file")
    try:
        backup_dir_obj.mkdir(parents=True, exist_ok=True)
        t = datetime.now().strftime("%Y%m%d_%H%M%S")
        bp = backup_dir_obj / f"{path_obj.stem}_{t}{path_obj.suffix}"
        shutil.copy2(path_obj, bp)
        return bp
    except Exception as e: raise FileOperationError(e)

def restore_latest_backup(target_path: str, backup_dir: str):
    path_obj, backup_dir_obj = Path(target_path), Path(backup_dir)
    if not backup_dir_obj.exists(): return None
    try:
        backups = list(backup_dir_obj.glob(f"{path_obj.stem}_*{path_obj.suffix}"))
        if not backups: return None
        latest = max(backups, key=lambda p: p.stat().st_mtime)
        shutil.copy2(latest, path_obj)
        return latest
    except Exception as e: raise FileOperationError(e)

def export_expenses_csv(path: str, manager) -> None: pass
def import_expenses_csv(path: str) -> list: return []
