import time
from pathlib import Path

def is_data_stale(path:Path | None, max_days = None, sources=())->bool:
    if path is None or not path.exists():
        return True

    written_at = path.stat().st_mtime

    if max_days is not None and time.time() - written_at > max_days * 86400:
        return True

    return any(s.stat().st_mtime > written_at for s in sources)
