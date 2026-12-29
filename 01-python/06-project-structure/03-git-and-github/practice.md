# Практика

## Задание 1. Локальный Git-репозиторий

Цель: создание репозитория, индекс, коммиты, diff, restore и revert. Команды для Bash (WSL). Выполнять в отдельной учебной папке.

### Создание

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

### Изменения и индекс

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

### Отмена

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

---

## Задание 2. Ветки и слияние

Цель: branch, switch, fast-forward, трёхстороннее слияние и разрешение конфликта.

### Создание и fast-forward

В отдельной папке task2:

```bash
git init -b main
```

Создать main.py:

```python
price = 1000
quantity = 1

print(price * quantity)
```

```bash
git add main.py
git commit -m "Initial commit"
git branch feature
git switch feature
```

Изменить quantity на 5.

```bash
git add main.py
git commit -m "Update quantity"
git switch main
git merge feature
git log --oneline --graph --all
git branch -d feature
```

Результат: Fast-forward, два коммита, quantity = 5.

### Независимое развитие веток

```bash
git switch -c discount
```

Изменить price на 800, затем:

```bash
git add main.py
git commit -m "Apply discount"
git switch main
```

В main изменить quantity на 10.

```bash
git add main.py
git commit -m "Update quantity to 10"
git merge discount
```

Git может обнаружить конфликт, поскольку изменяемые строки соседние. В выполненном задании возник именно такой конфликт:

```text
CONFLICT (content): Merge conflict in main.py
```

```bash
git status
nano main.py
```

Объединить изменения вручную, удалив все маркеры. Итоговый файл:

```python
price = 800
quantity = 10

print(price * quantity)
```

```bash
git add main.py
git commit -m "Merge discount into main"
git status
git log --oneline --graph --all
python3 main.py
git branch -d discount
```

Если конфликт не возник, merge-коммит создаётся самим Git (при обычном merge независимых веток), второй commit не нужен.

Граф на предоставленном снимке:

```text
*   f33ad61 (HEAD -> main) Merge discount into main
|\
| * f9d4970 (discount) Apply discount
* | bf024fd Update quantity to 10
|/
* e2369ec Update quantity
* 1bf3875 Initial commit
```

Пять коммитов, статус чистый, ожидаемый вывод 8000. Дополнительный повторный конфликт не выполняли, поскольку цель уже достигнута.

---

## Задание 3. Удалённый репозиторий и Pull Request

Цель: clone, push, fetch, pull, публикация ветки, PR.

### Клонирование и push

Создать отдельный учебный репозиторий GitHub с README, клонировать через SSH:

```bash
git clone git@github.com:OWNER/git_practice.git
cd git_practice
git remote -v
git branch -a
```

Подставить собственное имя владельца. Создать main.py:

```python
def revenue(price, quantity):
    return price * quantity


print(revenue(1500, 20))
```

```bash
git add main.py
git commit -m "Add revenue function"
git push
git log --oneline --graph --all
```

После clone upstream main уже обычно настроен; git push -u origin main тоже работает. После push main и origin/main указывают на один коммит.

### Fetch и pull

Отредактировать README на GitHub, создать коммит Update README.md. Добавить, например, строку Project for practicing Git and GitHub.

```bash
git fetch origin
git log --oneline --graph --all
git pull
git log --oneline --graph --all
```

После fetch origin/main впереди main; локальный README ещё старый. После pull ветки совпадают, README обновлён.

### Ветка и Pull Request

```bash
git switch -c feature-profit
```

Добавить в main.py:

```python
def profit(revenue, costs):
    return revenue - costs
```

```bash
git add main.py
git commit -m "Add profit function"
git push -u origin feature-profit
```

На GitHub создать PR из feature-profit в main, проверить Files changed, выполнить Merge pull request (обычный merge commit).

```bash
git switch main
git pull
git log --oneline --graph --all
git branch -d feature-profit
git log --oneline --graph --all
```

Результат на предоставленных снимках:

```text
*   8720326 (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1
|\
| * a7a3809 (origin/feature-profit) Add profit function
|/
* 3e68959 Update README.md
* 80c2c20 Add revenue function
* b3fd247 Initial commit
```

Удалена локальная feature-profit, но origin/feature-profit остаётся: удаление локальной ветки не удаляет серверную. Удаление серверной ветки при необходимости выполняется отдельно, после слияния.

Статус: публикация, PR, pull и удаление локальной ветки подтверждены снимками терминала. Отдельный учебный репозиторий не изменялся при оформлении этого конспекта.
