# Модули и пакеты — запуск всех четырёх самостоятельных проектов.
# Условия и формулы находятся в main.py каждого задания.
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    for number in range(1, 5):
        print(f"\nTask {number}", flush=True)
        subprocess.run(
            [sys.executable, str(root / f"task{number}" / "main.py")],
            check=True,
        )
