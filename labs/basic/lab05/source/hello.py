#!/usr/bin/env python3
import os
import sys
from datetime import datetime
# Добавляем импорты из шага 7
import flask
import requests

def hello_world():
    print("Hello AppSec World!")
    return "Hello AppSec World!"

def hello_user(name):
    message = f"Hello AppSec World from {name}!"
    print(message)
    return message

def show_system_info():
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    # Выводим версии библиотек для отчета
    print(f"Flask version: {flask.__version__}")
    print(f"Requests version: {requests.__version__}")
    print(f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def main():
    # Проверка работы библиотек
    if len(sys.argv) > 1:
        hello_user(sys.argv[1])
    else:
        hello_world()
    show_system_info()

if __name__ == "__main__":
    main()
