# Практика

## Задание 1 — жизненный цикл окружения (WSL)

Создать окружение, установить NumPy, посмотреть пакеты и версию, деактивировать и удалить. Команды выполнять по очереди из директории, где удобно создать task1. Если Ubuntu ещё не подготовлена, см. раздел 5 [теории](README.md).

```bash
mkdir -p task1
cd task1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
python -m pip list
python -m pip show numpy
python -c "import numpy; print(numpy.__version__)"
which python
python -c "import sys; print(sys.executable)"
deactivate
```

### Ожидаемые результаты (пример, не запись реального терминала)

- После активации: (.venv) в начале приглашения оболочки.
- После установки: Successfully installed numpy-<версия>.
- pip list: таблица с numpy и pip (и возможными дополнительными пакетами).
- pip show numpy: Name: numpy, Version: <версия>, Location: .../task1/.venv/lib/python3.12/site-packages (версия Python и путь могут отличаться).
- print(numpy.__version__): номер установленной версии.
- which python и sys.executable: путь к .../task1/.venv/bin/python.
- После deactivate префикс (.venv) исчезнет, а окружение останется на диске.

Если нужно завершить упражнение удалением, проверь директорию:

```bash
pwd
ls -a
rm -r .venv
ls -a
```

В последнем выводе .venv отсутствует. Удалять только созданное учебное окружение.

---

## Задание 2 — изоляция пакетов (WSL)

Два окружения с разными версиями requests. Версии выбраны для демонстрации изоляции, не для production.

```bash
mkdir -p task2
cd task2
python3 -m venv env1
python3 -m venv env2

source env1/bin/activate
python -m pip install requests==2.31.0
python -c "import requests; print(requests.__version__)"
deactivate

source env2/bin/activate
python -m pip install requests==2.32.5
python -c "import requests; print(requests.__version__)"
deactivate

source env1/bin/activate
python -c "import requests; print(requests.__version__)"
deactivate
```

### Ожидаемый вывод проверок

```text
2.31.0
2.32.5
2.31.0
```

Окружение env1 сохранило прежнюю версию. pip также устанавливает необходимые транзитивные зависимости. При необходимости проверить пути через echo "$VIRTUAL_ENV" и which python.

---

## Задание 3 — воспроизведение окружения (WSL)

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

### Ожидаемые результаты (иллюстрация)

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
