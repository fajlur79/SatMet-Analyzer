#!/usr/bin/env bash

VENV_DIR="venv"
REQ_FILE="requirement.txt"

echo -e "\e[1;34m[1/2] Virtual Environment\e[0m"
if [ ! -d "$VENV_DIR" ]; then
    echo " Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    echo -e " \e[1;32m  Venv created.\e[0m"
else
    echo -e " \e[1;32m  Virtual environment already exists.\e[0m"
fi

echo -e "\n\e[1;34m[2/2] Installing Dependencies\e[0m"
if [ ! -f "$REQ_FILE" ]; then
    echo -e " \e[1;31m  $REQ_FILE not found.\e[0m"
    exit 1
fi
./$VENV_DIR/bin/pip install -r "$REQ_FILE"
echo -e " \e[1;32m  Dependencies verified.\e[0m"

echo -e "\n================================================================="
if [[ "$1" == "--auto" ]]; then
    echo -e " \e[1;36m  Initialization Complete! Launching Analysis...\e[0m"
else
    echo -e " \e[1;36m  Initialization Complete! Run ./run.sh to start analysis.\e[0m"
fi
echo -e "=================================================================\n"