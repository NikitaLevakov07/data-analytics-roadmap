# Задание 1 — жизненный цикл окружения (WSL)

Создать окружение, установить NumPy, посмотреть пакеты и версию, деактивировать и удалить. Команды выполнять по очереди из директории, где удобно создать task1. Если Ubuntu ещё не подготовлена, см. раздел 5 [теории](../theory.md).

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

## Ожидаемые результаты (пример, не запись реального терминала)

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
