import json
from pathlib import Path

CONFIG_DIR = Path.home() / "prismlauncher-cli"
CONFIG_FILE = CONFIG_DIR / "config.json"


def get_config_structure() -> dict:
    config_structure = {
        "prismlauncher_instances_path": "data",
    }
    return config_structure


def get_app_dir() -> Path:
    return CONFIG_DIR


def detect_prismlaucher_path() -> Path:
    home = Path.home()

    possible_locations = {
        "Native (AUR/Pacman/APT)": home / ".local/share/PrismLauncher/instances",
        "Flatpak (Flathub)": home / ".var/app/org.prismlauncher.PrismLauncher/data/PrismLauncher/instances",
        "Snap Store": home / "snap/prismlauncher-alpo/current/.local/share/PrismLauncher/instances"
    }

    for install_type, path in possible_locations.items():
         if path.is_dir():
            print(f"Detected Prismlauncher Path via: {install_type}")
            return path

    print("❗ Error: Could not find Prismlauncher instaces!")
    return None


def get_config_data() -> dict | bool:
    try:
        with open(CONFIG_FILE, "r") as f:
            config: dict = json.load(f)
        return config
    except (json.JSONDecodeError, IOError):
        print("Error: Config file was corrupted or unreadable.")

        try:
            CONFIG_FILE.unlink(missing_ok=True)
            print(f"Successfully deleted the corrupted config file: {CONFIG_FILE}")
            return False
        except Exception as e:
            print(f"Failed to delete corrupted file(DO DELETE {CONFIG_FILE} MANUALY: {e})")
        return False


def save_path_to_config():
    detected_path = detect_prismlaucher_path()

    if not detected_path:
        print("Aborting cache save")
        return False

    write_config("prismlauncher_instances_path", str(detected_path))



def write_config(key: str, data: any) -> bool:
    allowed_structure = get_config_structure()

    if key not in allowed_structure.keys():
        print(f"{key} is not a valid configuration key")
        return False
    
    current_config = None
    
    if CONFIG_FILE.is_file():
        current_config = get_config_data()

    if not current_config or current_config is False:
        current_config = allowed_structure

    current_config[key] = str(data) if isinstance(data, Path) else data
    
    try:
        
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)

        with open(CONFIG_FILE, "w") as f:
            json.dump(current_config, f, indent=4)
        print(f"Successfully updated config entry: ['{key}']")
        return True
    except Exception as e:
        print(f"Failed to update config file: {e}")
        return False

