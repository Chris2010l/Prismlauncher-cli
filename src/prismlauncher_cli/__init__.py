from .util.storage import ensure_app_directories
from .util.config import save_path_to_config
from .util.get_user_options import get_options

def main() -> None:
    ensure_app_directories()
    save_path_to_config()

    get_options()

