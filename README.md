# Contact Management System

Консольная система управления контактами, разработанная на Python 3.13.

Приложение позволяет загружать контакты из JSON и CSV, искать и фильтровать их, сортировать, группировать и получать статистику по почтовым доменам.

## Возможности

- Загрузка контактов из JSON и CSV.
- Фильтрация по категории.
- Фильтрация по домену электронной почты.
- Поиск контактов по имени.
- Сортировка контактов по имени.
- Подсчёт контактов по почтовым доменам.
- Сохранение результатов в JSON.
- Логирование событий и ошибок.
- Три режима работы через командную строку.

## Структура проекта

```text
contacts-cli/
├── main.py
├── README.md
├── REPORT.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── contacts.json
│   └── app.log
├── src/
│   └── contactscli/
│       ├── logger.py
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
├── tests/
└── examples/
```

## Установка и запуск

Клонируйте репозиторий:

```bash
git clone <ССЫЛКА_НА_GITHUB>
cd contacts-cli
```

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его в PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Установите зависимости:

```powershell
pip install -r requirements.txt
```

Добавьте папку `src` в путь поиска модулей Python:

```powershell
$env:PYTHONPATH = "$PWD\src"
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Путь к входному JSON или CSV |
| `-o`, `--output` | Путь к выходному JSON |
| `-m`, `--mode` | Режим работы программы |
| `--category` | Фильтр по категории |
| `--search` | Поиск контактов по имени |
| `--domain` | Фильтр по домену почты |
| `-v`, `--verbose` | Подробный вывод DEBUG |
| `--help` | Справка по аргументам |

### Режимы работы

**process** — фильтрация и сортировка контактов.

**analyze** — поиск контактов по имени.

**stats** — подсчёт количества контактов по почтовым доменам.

## Примеры запуска

Фильтрация контактов по категории «работа» и домену `example.com`:

```powershell
python main.py -i data/contacts.json -o data/output.json --mode process --category работа --domain example.com
```

Поиск контактов по имени:

```powershell
python main.py -i data/contacts.json -o data/output.json --mode analyze --search иван
```

Подсчёт контактов по всем почтовым доменам:

```powershell
python main.py -i data/contacts.json -o data/output.json --mode stats
```

Подсчёт контактов только по домену `gmail.com` с подробным логированием:

```powershell
python main.py -i data/contacts.json -o data/output.json --mode stats --domain gmail.com --verbose
```

## Формат входных данных

Входной файл JSON содержит список контактов.

Каждый контакт представлен словарём со следующими полями:

```json
[
    {
        "name": "Иван Петров",
        "phone": "+79990000000",
        "email": "ivan@example.com",
        "category": "работа",
        "added_at": "2026-01-01"
    }
]
```

Поддерживаются форматы JSON и CSV.

Результаты обработки сохраняются в JSON-файл.

## Логирование

Для логирования используется стандартный модуль Python `logging`.

Записи сохраняются одновременно:
- в консоль;
- в файл `data/app.log`.

Используются уровни DEBUG, INFO, WARNING и ERROR.

Флаг `--verbose` включает подробный вывод сообщений DEBUG в консоль.

## Тестирование

Для запуска всех тестов:

```powershell
python -m unittest discover -s tests -v
```

Для измерения покрытия кода:

```powershell
coverage run --source=contactscli -m unittest discover -s tests -v
coverage report
```

Текущее покрытие кода — **86%**. Всего реализовано 23 теста.

## Профилирование

Профилирование выполняется с помощью `cProfile` и `timeit`.

Запуск профилирования через cProfile:

```powershell
python profile_cprofile.py
```

Сравнение времени выполнения режимов:

```powershell
python profile_timeit.py
```

Сравнение алгоритмов подсчёта почтовых доменов:

```powershell
python benchmark_optimization.py
```

Оптимизация подсчёта доменов с использованием `rpartition()` вместо `split()` показала ускорение примерно в 1.10 раза на наборе из 60 000 контактов.

## Автор

**Автор:** Перетыкин Роман Константинович
**Группа:** ИТ-1
**GitHub:** https://github.com/decider228337/contacts-cli