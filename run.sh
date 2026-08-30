#!/usr/bin/env bash

VENV_PYTHON="./venv/bin/python3"
SYSTEM_PYTHON="python3"

if [[ "$1" == "--system" ]]; then
    echo -e "\e[1;33m[Notice] Bypassing venv. Using system Python...\e[0m"
    exec $SYSTEM_PYTHON main.py
fi

if [ ! -f "$VENV_PYTHON" ]; then
    echo -e "\e[1;33m[Warning] Virtual environment not found.\e[0m"
    
    read -p "Proceed with initializing the environment? (y/n): " choice
    
    if [[ "${choice,,}" == "y" || "${choice,,}" == "yes" ]]; then
        ./setup.sh --auto
        
        if [ -f "$VENV_PYTHON" ]; then
            exec $VENV_PYTHON main.py
        else
            echo -e "\e[1;31m[Error] Setup failed. Exiting.\e[0m"
            exit 1
        fi
    else
        read -p "Do you want to run using your system's Python instead? (y/n): " sys_choice
        
        if [[ "${sys_choice,,}" == "y" || "${sys_choice,,}" == "yes" ]]; then
            if command -v $SYSTEM_PYTHON >/dev/null 2>&1; then
                echo -e "\n \e[1;34mLaunching with system Python...\e[0m"
                exec $SYSTEM_PYTHON main.py
            else
                echo -e "\n \e[1;31m[Error] System 'python3' command not found.\e[0m"
                exit 1
            fi
        else
            echo -e "Good choice 👍"
            echo -e "Bye bye!!"
            exit 1
        fi
    fi
fi


exec $VENV_PYTHON main.py