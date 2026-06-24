import sys
from pathlib import Path

# ==================== THÊM ĐƯỜNG DẪN ====================
ROOT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR))

# Nếu bạn để code trong thư mục src/ thì bỏ comment dòng dưới
# sys.path.insert(0, str(ROOT_DIR / "src"))

# ==================== IMPORT ====================
try:
    from ui.web.app import run_web
except ModuleNotFoundError:
    from src.ui.web.app import run_web

# ==================== CHẠY APP ====================
if __name__ == "__main__":
    run_web()
