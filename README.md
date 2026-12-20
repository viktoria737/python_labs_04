# Алгоритмический мини-пакет

Устанавливаемый Python-пакет с реализациями классических алгоритмов, структурой данных,
генераторами тестовых наборов и бенчмарком.

## Возможности

* Реализуются итеративно и рекурсивно числа Фибоначчи.
* Используется сортировка insertion и quick.
* Пустой список и дубликаты поддерживаются.
* Отрицательные числа поддерживаются.
* Поведение при неверном типе документировано.
* Операции: добавление, извлечение, просмотр следующего элемента, len, bool.


## Установка

Создание виртуального окружения:

```bash
python -m venv .venv
```

Активация окружения:

```bash
#Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\Activate.ps1
```

Установка пакета:

```bash
pip install -e .[dev]
```

### Запуск бенчмарка

```bash
python run_benchmark.py
```

Скрипт:
1. Генерирует тестовые наборы всех 5 типов × 3 размера (100, 1 000, 10 000).
2. Запускает оба алгоритма сортировки по 5 раз на каждом наборе.
3. Усредняет время и выводит Markdown-таблицу в консоль.
4. Сохраняет те же результаты в CSV-файл `benchmark_results.csv`.


## Пример результатов бенчмарка

| Algorithm | Dataset | Size | Avg Time (s) | Expected Complexity |
|---|---|---|---|---|
| Insertion Sort | Random | 100 | 0.000422 | O(n²) |
| Insertion Sort | Random | 1000 | 0.039715 | O(n²) |
| Insertion Sort | Random | 10000 | 3.104763 | O(n²) |
| Insertion Sort | Sorted | 10000 | 0.001485 | O(n²) |
| Insertion Sort | Reversed | 10000 | 6.553562 | O(n²) |
| Merge Sort | Random | 100 | 0.000182 | O(n log n) |
| Merge Sort | Random | 1000 | 0.002118 | O(n log n) |
| Merge Sort | Random | 10000 | 0.026362 | O(n log n) |


### Ограничение рекурсии в Python

По умолчанию Python устанавливает лимит глубины рекурсии равным **1000**:

Это означает, что `fibonacci_recursive(1000)` и больше вызовут ошибку.

Для чисел `n > 1000` следует использовать итеративную версию — она не имеет
такого ограничения и работает за линейное время.


## Структура проекта

```text
lab_04/
├── src/
│   └── algo_package/
│       ├── __init__.py
│       ├── benchmark.py
│       ├── data_structures.py
│       ├── generators.py
│       ├── recursive.py
│       └── sorting.py
│
│── tests/
│   ├── __init__.py
│   ├── test_data_structures.py
│   ├── test_generators.py
│   ├── test_recursive.py
│   └── test_sorting.py
│
├── pyproject.toml 
├── README.md
└── run_benchmark.py

```