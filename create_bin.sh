#!/bin/bash
cd "$(dirname "$0")"

echo $PWD

uv run pyinstaller --onefile --name prismlauncher-cli run.py
