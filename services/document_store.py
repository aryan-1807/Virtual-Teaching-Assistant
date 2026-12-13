import os
import pickle
import shutil
import time

BASE_DIR = "data/processed"
DOCUMENT_PATH = os.path.join(BASE_DIR, "document.txt")
VECTOR_PATH = os.path.join(BASE_DIR, "vector_store.pkl")


def _session_dir(session_id=None):
    if not session_id:
        return BASE_DIR
    safe_id = os.path.basename(str(session_id))
    return os.path.join(BASE_DIR, safe_id)


def _paths(session_id=None):
    directory = _session_dir(session_id)
    return (
        directory,
        os.path.join(directory, "document.txt"),
        os.path.join(directory, "vector_store.pkl"),
    )


def save_document(text, session_id=None):
    directory, doc_path, _ = _paths(session_id)
    os.makedirs(directory, exist_ok=True)

    with open(doc_path, "w", encoding="utf-8") as f:
        f.write(text)


def load_document(session_id=None):
    _, doc_path, _ = _paths(session_id)
    if not os.path.exists(doc_path):
        return ""

    with open(doc_path, "r", encoding="utf-8") as f:
        return f.read()


def save_vector_store(index, chunks, session_id=None):
    directory, _, vec_path = _paths(session_id)
    os.makedirs(directory, exist_ok=True)

    with open(vec_path, "wb") as f:
        pickle.dump(
            {
                "index": index,
                "chunks": chunks,
            },
            f,
        )


def load_vector_store(session_id=None):
    _, _, vec_path = _paths(session_id)
    if not os.path.exists(vec_path):
        return None, None

    with open(vec_path, "rb") as f:
        data = pickle.load(f)

    return data["index"], data["chunks"]


def clear_session_storage(session_id):
    if not session_id:
        return
    directory = _session_dir(session_id)
    try:
        if os.path.isdir(directory):
            shutil.rmtree(directory)
    except Exception:
        pass


def cleanup_old_sessions(max_age_hours=24):
    """Best-effort cleanup of per-session directories older than max_age_hours."""
    try:
        if not os.path.isdir(BASE_DIR):
            return
        cutoff = time.time() - (max_age_hours * 3600)
        for entry in os.scandir(BASE_DIR):
            if not entry.is_dir():
                continue
            try:
                if entry.stat().st_mtime < cutoff:
                    shutil.rmtree(entry.path)
            except Exception:
                pass
    except Exception:
        pass
