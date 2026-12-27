# Задание 3 — воспроизведение окружения (WSL)

Из одной директории с учебными проектами:

```bash
mkdir -p task3
cd task3
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas
python -m pip freeze > requirements.txt
cat requirements.txt

cat > main.py <<'PY'
import numpy as np
import pandas as pd

print(np.__version__)
print(pd.__version__)
PY

python main.py
deactivate

python3 -m venv .venv_test
source .venv_test/bin/activate
python -m pip install -r requirements.txt
python main.py
python -m pip check
deactivate

cat > .gitignore <<'EOF'
.venv/
.venv_test/
__pycache__/
*.pyc
EOF
cat .gitignore
```

Вместо heredoc можно создать main.py и .gitignore через touch и заполнить в VS Code. Символ > перезаписывает целевой файл; применять к новым учебным файлам.

## Ожидаемые результаты (иллюстрация)

requirements.txt содержит строки вида:

```text
numpy==<установленная версия>
pandas==<установленная версия>
<другие необходимые установленные пакеты с версиями>
```

Это шаблон показанного результата, не готовый requirements.txt. Реальный файл формируется pip freeze. В него попадут и транзитивные зависимости.

Первый запуск main.py, например:

```text
2.2.0
2.2.3
```

После установки требований во второе окружение — точно те же версии (при успешном восстановлении на той же системе и версии Python).

Проверка pip check:

```text
No broken requirements found.
```

Финальная структура:

```text
task3/
├── .venv/
├── .venv_test/
├── main.py
├── requirements.txt
└── .gitignore
```

В Git загружаются только исходный код, файл требований и .gitignore; обе директории окружений остаются локально.
