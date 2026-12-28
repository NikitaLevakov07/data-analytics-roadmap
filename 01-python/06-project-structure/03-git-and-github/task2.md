# Задание 2. Ветки и слияние

Цель: branch, switch, fast-forward, трёхстороннее слияние и разрешение конфликта.

## Создание и fast-forward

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

## Независимое развитие веток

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
