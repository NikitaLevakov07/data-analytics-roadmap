# Задание 2 — изоляция пакетов (WSL)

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

## Ожидаемый вывод проверок

```text
2.31.0
2.32.5
2.31.0
```

Окружение env1 сохранило прежнюю версию. pip также устанавливает необходимые транзитивные зависимости. При необходимости проверить пути через echo "$VIRTUAL_ENV" и which python.
