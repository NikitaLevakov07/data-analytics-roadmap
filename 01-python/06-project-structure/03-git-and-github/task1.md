# Задание 1. Локальный Git-репозиторий

Цель: создание репозитория, индекс, коммиты, diff, restore и revert. Команды для Bash (WSL). Выполнять в отдельной учебной папке.

## Создание

```bash
mkdir -p git_practice/task1
cd git_practice/task1
git init -b main
ls -a
git status
git config user.name
git config user.email
```

Результат: папка .git, статус On branch main / No commits yet.

Создать main.py (например, nano main.py):

```python
price = 1500
quantity = 20

revenue = price * quantity
print(revenue)
```

```bash
git status
git add main.py
git status
git commit -m "Initial commit"
git log --oneline
```

До add файл untracked, после add — new file в Changes to be committed. После commit рабочая копия чистая.

## Изменения и индекс

Изменить quantity на 30.

```bash
git diff
git add main.py
git diff
git diff --staged
git commit -m "Update quantity"
git diff HEAD~1 HEAD
```

Ожидаемая разница: quantity = 20 → 30. После add обычный diff пуст, staged показывает изменение.

## Отмена

Изменить price на 5000.

```bash
git restore main.py
```

Цена снова 1500. Затем изменить price на 2000.

```bash
git add main.py
git restore --staged main.py
git status
git add main.py
git commit -m "Update price"
git revert HEAD
git log --oneline
git status
python3 main.py
```

После restore --staged цена остаётся 2000, но изменение не подготовлено. При revert сохранить сообщение нового коммита, если откроется редактор.

Итог:

```text
Revert "Update price"
Update price
Update quantity
Initial commit
```

Четыре коммита; рабочая копия чистая; вывод 45000.

Статус: выполнено по сообщению пользователя. Команды и ожидаемые результаты приведены для повторения; точный локальный журнал не предоставлен.
