from pathlib import Path
import json
import requests
from .sync import distrubate_config
from .config import get_app_dir
from .config import get_config_structure
from .config import get_config_data


APP_DIR = get_app_dir()
CONFIG_FILE = APP_DIR / "config.json"


def ensure_app_directories() -> bool:
    if not get_app_dir().is_dir():
        get_app_dir().mkdir(parents=True, exist_ok=True)

    if not CONFIG_FILE.is_file():
        config_data = get_config_structure()
        config_json = json.dumps(config_data)
        with open(CONFIG_FILE, "w") as f:
            f.write(config_json)
        return True

    return False


def download_options_from_minecraft() -> None:
    url = "https://raw.githubusercontent.com/1772026/.minecraft/refs/heads/master/options.txt"
    res = requests.get(url)
    APP_DIR = get_app_dir()
    OPTIONS_FILE = APP_DIR / "options.txt"

    try:
        with open(OPTIONS_FILE, "w") as f:
            f.write(res.text)
    except Exception as e:
        print(f"Failed to set config: {e}")
    

def set_config(file_name) -> bool:

    if file_name.startswith("Sync"):
        universal_dest_file = get_app_dir() / "options.txt"
        
        # Sicherheits-Check: Existiert überhaupt schon eine universelle Datei?
        if not universal_dest_file.is_file():
            print("Error: You haven't set a Master template yet! Please select an instance first.")
            return False
            
        print("Existing universal config found. Proceeding straight to distribution...")
        return True
    
    config_data = get_config_data()
    instances_path_str = config_data.get("prismlauncher_instances_path")
    instances_path = Path(instances_path_str)
    options_file = instances_path / file_name / "minecraft" / "options.txt"
    universal_dest_file = APP_DIR / "options.txt"

    try:
        if file_name == "Normal Minecraft":
            download_options_from_minecraft()
            return True

        with open(options_file, "r") as f:
            file_content = f.read()

        with open(universal_dest_file, "w") as f:
            f.write(file_content)

        distrubate_config(file_name)
        
        print("universal config set sucessfully")

    except Exception as e:
        print(f"Failed to set the config file: {e}")
        return False

