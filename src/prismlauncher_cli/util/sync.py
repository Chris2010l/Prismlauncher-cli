from pathlib import Path
import os
import shutil
from .config import get_app_dir
from .config import get_config_data

def distrubate_config(master_instance_name: str) -> bool:
    APP_DIR = get_app_dir()
    UNIVERSAL_OPTIONS_FILE = APP_DIR / "options.txt"
    PRISMLAUNCHER_INSTANCES = get_config_data()["prismlauncher_instances_path"]

    if not UNIVERSAL_OPTIONS_FILE:
        print(f"Error: Cannot find: {UNIVERSAL_OPTIONS_FILE}")
        return False

    print("\n Syncing universal options to other instances...")

    try:
        with os.scandir(PRISMLAUNCHER_INSTANCES) as entries:
            for entry in entries:
                if entry.is_dir():
                    if entry.name == master_instance_name:
                        continue

                    instance_options = PRISMLAUNCHER_INSTANCES / Path(entry.name) / "minecraft" / "options.txt"
                    instance_backup = PRISMLAUNCHER_INSTANCES / Path(entry.name) / "minecraft" / "options.txt.bak"

                    if instance_options.parent.is_dir():
                        try:
                            if instance_options.is_file():
                                shutil.copy2(instance_options, instance_backup)
                                print(f"Backup created for -> {entry.name}")

                                shutil.copy2(UNIVERSAL_OPTIONS_FILE, instance_options)
                                print(f"Sucessfully synced -> {entry.name}")

                        except Exception as e:
                            print(f"Could not not sync to instance {entry.name}: {e}")

    except Exception as e:
        print(f"Could not sync(critical): {e}")
        return False

    print(f"Completed syncing!!!")
    return False


