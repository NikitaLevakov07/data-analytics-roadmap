# Дорожная карта

[← Главная](README.md) · [Прогресс](PROGRESS.md)

Цель — подготовиться к стажировке в продуктовой аналитике, сохраняя общее направление DS/ML.

Python и NumPy проходим ускоренно с диагностикой пробелов. Pandas, визуализация, SQL, статистика, продуктовая аналитика и BI — основной трек. ML и алгоритмы — дополнительный трек; при наличии времени можно изучать параллельно.

## [01-python — Python](01-python/)

- [ ] [Основы и коллекции](01-python/01-basics-and-collections/) — Типы, изменяемость, is и ==, условия, циклы, list, tuple, dict, set, срезы, comprehensions, копирование и сортировка.
- [ ] [Функции](01-python/02-functions/) — Аргументы, *args, **kwargs, LEGB, lambda, рекурсия, замыкания и декораторы.
- [ ] [ООП](01-python/03-oop/) — Классы, наследование, композиция, магические методы, property, dataclass.
- [ ] [Файлы и исключения](01-python/04-files-and-exceptions/) — with, pathlib, CSV, JSON, try/except, raise, datetime; дополнительно HTTP и API.
- [ ] [Итераторы и генераторы](01-python/05-iterators-and-generators/) — iter, next, yield, enumerate, zip, map, filter, collections, itertools.
- [ ] [Организация проектов](01-python/06-project-structure/) — Модули, pip, venv, Git, requirements, типизация, PEP 8, отладка, pytest.

## [02-numpy — NumPy](02-numpy/)

- [ ] [Массивы и типы](02-numpy/01-arrays-and-dtypes/) — array, dtype, astype, size, itemsize, nbytes, arange, linspace, zeros, ones, full, eye, diag.
- [ ] [Формы и оси](02-numpy/02-shape-and-dimensions/) — shape, ndim, reshape, resize, transpose, expand_dims, squeeze, newaxis, ravel, flatten.
- [ ] [Индексация и маски](02-numpy/03-indexing-and-masks/) — Срезы, fancy indexing, булева индексация, сравнения, any/all, NaN и inf, логические функции, итерация.
- [ ] [Представления и копии](02-numpy/04-view-and-copy/) — view, copy, shares_memory, общая память, операции на месте.
- [ ] [Объединение и разделение](02-numpy/05-joining-and-splitting/) — concatenate, stack, hstack, vstack, column_stack, split, array_split, append, delete.
- [ ] [Агрегации](02-numpy/06-aggregation/) — axis, sum, mean, median, std, var, min/max, argmin/argmax, кумулятивные операции.
- [ ] [Матричные операции](02-numpy/07-matrix-operations/) — Поэлементные операции, dot, matmul, @, транспонирование, базовый линал.
- [ ] [Транслирование](02-numpy/08-broadcasting/) — Согласование форм, векторизация, правила dtype и in-place, unique и операции над множествами.
- [ ] [Итоговая практика](02-numpy/09-final-practice/) — Комплексное задание, итоговый тест и прикладной анализ данных.

## [03-pandas — Pandas](03-pandas/)

- [ ] [Series и DataFrame](03-pandas/01-series-and-dataframe/) — Индексы, столбцы, типы, shape, info, describe.
- [ ] [Чтение данных](03-pandas/02-reading-data/) — CSV, Excel, JSON, параметры загрузки и сохранения.
- [ ] [Фильтрация и сортировка](03-pandas/03-filtering-and-sorting/) — Маски, query, sort_values, sort_index.
- [ ] [Индексация](03-pandas/04-indexing/) — loc, iloc, выбор строк и столбцов, присваивание.
- [ ] [Пропуски и дубликаты](03-pandas/05-missing-values-and-duplicates/) — isna, fillna, dropna, duplicated, drop_duplicates.
- [ ] [Преобразование данных](03-pandas/06-data-transformation/) — astype, rename, assign, map, apply, строковые операции.
- [ ] [Группировки и агрегации](03-pandas/07-groupby-and-aggregation/) — groupby, agg, transform, value_counts.
- [ ] [Объединение таблиц](03-pandas/08-merge-join-concat/) — merge, join, concat, ключи и кардинальность.
- [ ] [Сводные таблицы](03-pandas/09-pivot-tables/) — pivot, pivot_table, melt, crosstab.
- [ ] [Даты и временные ряды](03-pandas/10-datetime/) — to_datetime, dt, resample.
- [ ] [Оконные вычисления](03-pandas/11-window-functions/) — rolling, expanding, shift, diff, cumsum.
- [ ] [Исследовательский анализ](03-pandas/12-eda/) — Очистка, проверка данных, распределения, сегменты, выводы.

## [04-visualization — Matplotlib и Seaborn](04-visualization/)

- [ ] [Основы Matplotlib](04-visualization/01-matplotlib-basics/) — Figure, Axes, подписи, легенды, шкалы.
- [ ] [Линейные и столбчатые графики](04-visualization/02-line-and-bar-charts/) — Динамика, сравнение категорий.
- [ ] [Гистограммы](04-visualization/03-histograms/) — Распределения, интервалы, плотность.
- [ ] [Диаграммы рассеяния](04-visualization/04-scatter-plots/) — Связи числовых признаков.
- [ ] [Boxplot](04-visualization/05-boxplots/) — Квартили, выбросы, группы.
- [ ] [Тепловые карты](04-visualization/06-heatmaps/) — Корреляции, когорты.
- [ ] [Подграфики](04-visualization/07-subplots/) — Компоновка, общие оси, сохранение.
- [ ] [Seaborn](04-visualization/08-seaborn/) — Графики распределений, категорий и зависимостей.
- [ ] [Итоговая практика](04-visualization/09-final-practice/) — Выбор графиков, визуализация, интерпретация.

## [05-sql — SQL и PostgreSQL](05-sql/)

- [ ] [Реляционные базы данных](05-sql/01-relational-databases/) — Таблицы, схемы, связи, типы данных.
- [ ] [SELECT и фильтрация](05-sql/02-select-and-filtering/) — SELECT, WHERE, DISTINCT, ORDER BY, LIMIT, LIKE.
- [ ] [Агрегирующие функции](05-sql/03-aggregation/) — COUNT, SUM, AVG, MIN, MAX.
- [ ] [GROUP BY и HAVING](05-sql/04-groupby-and-having/) — Группировка, порядок выполнения.
- [ ] [JOIN](05-sql/05-joins/) — INNER, LEFT, RIGHT, FULL, CROSS, кардинальность.
- [ ] [Подзапросы](05-sql/06-subqueries/) — IN, EXISTS, коррелированные подзапросы.
- [ ] [CTE](05-sql/07-cte/) — WITH, многоэтапные запросы.
- [ ] [Оконные функции](05-sql/08-window-functions/) — OVER, PARTITION BY, ORDER BY, ROW_NUMBER, RANK, LAG, LEAD, рамки окна.
- [ ] [CASE и NULL](05-sql/09-case-and-null/) — CASE WHEN, COALESCE, NULLIF.
- [ ] [Даты и строки](05-sql/10-datetime/) — Интервалы, date_trunc, EXTRACT, строковые функции.
- [ ] [Операции над множествами](05-sql/11-set-operations/) — UNION, UNION ALL, INTERSECT, EXCEPT.
- [ ] [DDL и DML](05-sql/12-ddl-and-dml/) — CREATE, ALTER, INSERT, UPDATE, DELETE.
- [ ] [Ключи и нормализация](05-sql/13-keys-and-normalization/) — PK, FK, ограничения, нормальные формы.
- [ ] [Индексы](05-sql/14-indexes/) — B-tree, выбор индекса.
- [ ] [Транзакции](05-sql/15-transactions/) — ACID, COMMIT, ROLLBACK, уровни изоляции.
- [ ] [Оптимизация запросов](05-sql/16-query-optimization/) — EXPLAIN, планы, производительность, продуктовые SQL-кейсы.

## [06-statistics — Статистика](06-statistics/)

- [ ] [Описательная статистика](06-statistics/01-descriptive-statistics/) — Среднее, медиана, мода, квантили, разброс.
- [ ] [Теория вероятностей](06-statistics/02-probability/) — События, условная вероятность, независимость, Байес.
- [ ] [Распределения](06-statistics/03-distributions/) — ДСВ, НСВ, Бернулли, биномиальное, геометрическое, гипергеометрическое, Пуассона, равномерное, показательное, нормальное.
- [ ] [Математическое ожидание и дисперсия](06-statistics/04-expectation-and-variance/) — Свойства, моменты, стандартное отклонение.
- [ ] [Ковариация и корреляция](06-statistics/05-covariance-and-correlation/) — Совместные распределения, условные ожидания, причинность.
- [ ] [Выборки и оценки](06-statistics/06-sampling-and-estimation/) — Смещение, состоятельность, стандартная ошибка, bootstrap.
- [ ] [ЦПТ](06-statistics/07-central-limit-theorem/) — Закон больших чисел, центральная предельная теорема.
- [ ] [Доверительные интервалы](06-statistics/08-confidence-intervals/) — Оценки среднего и долей, интерпретация.
- [ ] [Проверка гипотез](06-statistics/09-hypothesis-testing/) — p-value, ошибки I и II рода, множественное тестирование.
- [ ] [Статистические критерии](06-statistics/10-statistical-tests/) — t-тест, тесты долей, χ², непараметрические критерии.
- [ ] [SciPy](06-statistics/11-scipy/) — Распределения и статистические тесты на Python.

## [07-product-analytics — Продуктовая аналитика](07-product-analytics/)

- [ ] [Продуктовое мышление](07-product-analytics/01-product-thinking/) — Цели, события, качество трекинга, продуктовые кейсы и интервью.
- [ ] [Метрики активности](07-product-analytics/02-activity-metrics/) — DAU, WAU, MAU, активация и вовлечённость.
- [ ] [Retention и Churn](07-product-analytics/03-retention-and-churn/) — Удержание, отток, определения и расчёт.
- [ ] [Stickiness](07-product-analytics/04-stickiness/) — Частота использования и отношение DAU/MAU.
- [ ] [Конверсия и воронки](07-product-analytics/05-conversion-and-funnels/) — Шаги, знаменатели, узкие места.
- [ ] [Когортный анализ](07-product-analytics/06-cohort-analysis/) — Когорты, retention-матрицы, сравнение групп.
- [ ] [Финансовые метрики](07-product-analytics/07-revenue-metrics/) — Revenue, ARPU, ARPPU, монетизация и рост.
- [ ] [LTV и CAC](07-product-analytics/08-ltv-and-cac/) — Ценность клиента и стоимость привлечения.
- [ ] [Юнит-экономика](07-product-analytics/09-unit-economics/) — Маржа, вклад, окупаемость.
- [ ] [Деревья метрик](07-product-analytics/10-metric-trees/) — North Star, декомпозиция, защитные метрики.
- [ ] [Сегментация](07-product-analytics/11-segmentation/) — Группы пользователей и сравнение поведения.
- [ ] [Гипотезы](07-product-analytics/12-hypotheses/) — Постановка и приоритизация.
- [ ] [A/B-тестирование](07-product-analytics/13-ab-testing/) — Дизайн эксперимента, рандомизация, SRM, диагностика.
- [ ] [Мощность и размер выборки](07-product-analytics/14-power-and-sample-size/) — MDE, α, β, статистическая мощность.
- [ ] [Интерпретация](07-product-analytics/15-interpretation/) — Эффект, неопределённость, причинность, коммуникация и рекомендации.

## [08-excel-and-bi — Excel, Google Sheets и BI](08-excel-and-bi/)

- [ ] [Основы электронных таблиц](08-excel-and-bi/01-excel-basics/) — Excel и Google Sheets, ссылки, форматы, фильтры.
- [ ] [Формулы](08-excel-and-bi/02-formulas/) — SUMIFS, COUNTIFS, IF и обработка ошибок.
- [ ] [Функции поиска](08-excel-and-bi/03-lookup-functions/) — ВПР, XLOOKUP, INDEX/MATCH.
- [ ] [Сводные таблицы](08-excel-and-bi/04-pivot-tables/) — Группировки, срезы, агрегаты.
- [ ] [Очистка данных](08-excel-and-bi/05-data-cleaning/) — Пропуски, дубликаты, текст, Power Query дополнительно.
- [ ] [DataLens](08-excel-and-bi/06-datalens/) — Датасеты, вычисляемые поля, чарты.
- [ ] [Подключение данных](08-excel-and-bi/07-database-connections/) — PostgreSQL, модели данных, связи.
- [ ] [Дашборды](08-excel-and-bi/08-dashboards/) — Дизайн, фильтры, KPI, проверка метрик.

## [09-machine-learning — Machine Learning](09-machine-learning/)

- [ ] [Основы ML](09-machine-learning/01-ml-basics/) — Типы задач, признаки и цели, train/test, базовые модели.
- [ ] [Линейная регрессия](09-machine-learning/02-linear-regression/) — МНК, веса, предсказание.
- [ ] [Функции потерь](09-machine-learning/03-loss-functions/) — MSE, MAE, log loss.
- [ ] [Градиентный спуск](09-machine-learning/04-gradient-descent/) — Градиент, шаг, сходимость.
- [ ] [Регуляризация](09-machine-learning/05-regularization/) — L1, L2, смещение и дисперсия.
- [ ] [Логистическая регрессия](09-machine-learning/06-logistic-regression/) — Сигмоида, вероятность, классификация.
- [ ] [KNN](09-machine-learning/07-knn/) — Метрики расстояния, масштабирование.
- [ ] [Деревья решений](09-machine-learning/08-decision-trees/) — Критерии разбиения, глубина.
- [ ] [Случайный лес](09-machine-learning/09-random-forest/) — Bagging, случайные признаки.
- [ ] [Градиентный бустинг](09-machine-learning/10-gradient-boosting/) — Последовательное обучение, ансамбли.
- [ ] [Метрики качества](09-machine-learning/11-quality-metrics/) — Регрессия, precision, recall, F1, ROC-AUC.
- [ ] [Кросс-валидация](09-machine-learning/12-cross-validation/) — Разбиение, подбор гиперпараметров.
- [ ] [Переобучение](09-machine-learning/13-overfitting/) — Недообучение, кривые обучения, утечки.
- [ ] [Предобработка](09-machine-learning/14-preprocessing/) — Пропуски, кодирование, масштабирование, feature engineering.
- [ ] [Scikit-learn](09-machine-learning/15-scikit-learn/) — Pipeline, fit/predict, воспроизводимость, интерпретация моделей.
- [ ] [Кластеризация](09-machine-learning/16-clustering/) — K-means, расстояния, оценка кластеров.
- [ ] [PCA](09-machine-learning/17-pca/) — Снижение размерности, дисперсия.

## [10-algorithms — Алгоритмы и структуры данных](10-algorithms/)

- [ ] [Сложность](10-algorithms/01-complexity/) — Big O, время и память, рекурсия.
- [ ] [Массивы и хеш-таблицы](10-algorithms/02-arrays-and-hash-tables/) — list, dict, set, частоты, поиск.
- [ ] [Сортировки](10-algorithms/03-sorting/) — Insertion, Merge, Quick, counting sort.
- [ ] [Бинарный поиск](10-algorithms/04-binary-search/) — Границы, поиск по ответу.
- [ ] [Два указателя](10-algorithms/05-two-pointers/) — Задачи на массивы и строки.
- [ ] [Скользящее окно](10-algorithms/06-sliding-window/) — Непрерывные участки и метрики.
- [ ] [Префиксные суммы](10-algorithms/07-prefix-sums/) — Запросы сумм по диапазонам.
- [ ] [Стек и очередь](10-algorithms/08-stack-and-queue/) — LIFO, FIFO, deque, heap и top-K.
- [ ] [Деревья и графы](10-algorithms/09-trees-and-graphs/) — Представление, деревья поиска.
- [ ] [BFS и DFS](10-algorithms/10-bfs-and-dfs/) — Обходы и задачи на графы.
- [ ] [Динамическое программирование](10-algorithms/11-dynamic-programming/) — Мемоизация, табуляция, базовые задачи.
