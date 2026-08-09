from .storage import get_config_data
import os
import inquirer
from pathlib import Path
from .storage import set_config
from .sync import distrubate_config

def get_options() -> None:
    CONFIG = get_config_data()
    INSTANCES_PATH = CONFIG.get("prismlauncher_instances_path")

    instances = ["Sync", "Normal Minecraft"]
    
    try:
        with os.scandir(INSTANCES_PATH) as entries:
            for entry in entries:
                if entry.is_dir():
                    option_file = Path(entry.path) / "minecraft" / "options.txt"
                    if option_file.is_file():
                        instances.append(entry.name)
    except Exception as e:
        print(f"Failed to scan directory: {e}")


    questions = [
        inquirer.List(
            "master_selection",
            message="Select your Master Instance (source of your settings)",
            choices=instances
        )
    ]

    answers = inquirer.prompt(questions)

    if answers:
        print(f"You have selected: {answers["master_selection"]}")
        set_config(answers["master_selection"])

    return None
        
    

    
