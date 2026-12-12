"""Часы в терминале: показывают текущее время и обновляются каждую секунду.

Запуск:  python3 clock.py
Остановить:  Ctrl+C
"""

import time
from datetime import datetime


def main():
    print("Текущее время (остановить: Ctrl+C)")
    try:
        while True:
            now = datetime.now().strftime("%d.%m.%Y  %H:%M:%S")
            # \r возвращает курсор в начало строки, поэтому время обновляется на месте
            print(f"\r{now}", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nПока!")


if __name__ == "__main__":
    main()
