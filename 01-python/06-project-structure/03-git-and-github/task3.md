# Задание 3. Удалённый репозиторий и Pull Request

Цель: clone, push, fetch, pull, публикация ветки, PR.

## Клонирование и push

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

## Fetch и pull

Отредактировать README на GitHub, создать коммит Update README.md. Добавить, например, строку Project for practicing Git and GitHub.

```bash
git fetch origin
git log --oneline --graph --all
git pull
git log --oneline --graph --all
```

После fetch origin/main впереди main; локальный README ещё старый. После pull ветки совпадают, README обновлён.

## Ветка и Pull Request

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
