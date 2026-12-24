# contacts-cli — система управления контактами

Консольное приложение для хранения, поиска, фильтрации и анализа списка контактов. Программа читает контакты из JSON- или CSV-файла, позволяет отбирать их по категории и домену электронной почты, искать по имени, сортировать результаты и сохранять их в файл. Также приложение предоставляет статистику по почтовым доменам.

**Репозиторий:** https://github.com/decider228337/contacts-cli  
**Автор:** Роман Перетыкин  
**Группа:** ИТ-1

## Возможности

- загрузка контактов из JSON и CSV;
- фильтрация по категории и домену электронной почты;
- поиск контактов по имени;
- сортировка результатов по имени;
- подсчёт количества адресов по почтовым доменам;
- поиск дубликатов и группировка контактов по категориям;
- сохранение результата в JSON;
- логирование в консоль и `data/app.log`;
- подробный режим работы через `--verbose`.

## Требования

- Python 3.10 или новее;
- Git;
- зависимости из `requirements.txt`.

В проекте используется стандартный `unittest`. Для измерения покрытия применяется пакет `coverage`.

## Установка и запуск

### Windows PowerShell

Откройте PowerShell и выполните команды:

```powershell
git clone https://github.com/decider228337/contacts-cli.git
cd contacts-cli

py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
$env:PYTHONPATH = "$PWD\src"

python main.py --help
```

Если PowerShell запрещает запуск скрипта активации виртуального окружения, разрешите его только для текущего окна терминала:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

После активации виртуального окружения и настройки `PYTHONPATH` можно запускать команды приложения из корневой папки проекта.

### Linux Bash

```bash
git clone https://github.com/decider228337/contacts-cli.git
cd contacts-cli

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
export PYTHONPATH="$PWD/src"

python main.py --help
```

После активации `.venv` команда `python` использует интерпретатор виртуального окружения. В новом окне терминала нужно снова активировать окружение и задать `PYTHONPATH`:

```bash
cd contacts-cli
source .venv/bin/activate
export PYTHONPATH="$PWD/src"
```

## Структура проекта

```text
contacts-cli/
├── data/
│   └── contacts.json          # пример входных данных
├── examples/
│   └── demo_usage.sh          # демонстрация запуска в Bash
├── src/
│   └── contactscli/
│       ├── __init__.py        # версия пакета и публичные экспорты
│       ├── logger.py          # настройка логирования
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── contact_book.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── test_analyzers.py
│   ├── test_decorators.py
│   ├── test_edge_cases.py
│   ├── test_factories.py
│   ├── test_logger.py
│   └── test_pipeline.py
├── main.py
├── profile_cprofile.py
├── profile_timeit.py
├── benchmark_optimization.py
├── requirements.txt
├── .gitignore
├── LICENSE
├── README.md
└── REPORT.md
```

Сгенерированные файлы, например `data/app.log`, `data/output.json`, `data/profile_cprofile.txt` и `.coverage`, создаются во время работы и не являются исходными входными данными.

## Формат входных данных

JSON-файл содержит список объектов-контактов. Каждый контакт имеет пять строковых полей: `name`, `phone`, `email`, `category`, `added_at`.

Пример `data/contacts.json`:

```json
[
  {
    "name": "Иван Петров",
    "phone": "+7-921-123-45-67",
    "email": "ivan@example.com",
    "category": "работа",
    "added_at": "2026-01-15"
  },
  {
    "name": "Мария Сидорова",
    "phone": "+7-911-987-65-43",
    "email": "maria@gmail.com",
    "category": "учёба",
    "added_at": "2026-02-20"
  }
]
```

Для CSV используются те же названия столбцов в первой строке:

```csv
name,phone,email,category,added_at
Иван Петров,+7-921-123-45-67,ivan@example.com,работа,2026-01-15
Мария Сидорова,+7-911-987-65-43,maria@gmail.com,учёба,2026-02-20
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Обязательный путь к входному JSON- или CSV-файлу |
| `-o`, `--output` | Обязательный путь к выходному JSON-файлу |
| `-m`, `--mode` | Обязательный режим: `process`, `analyze` или `stats` |
| `--category` | Фильтрация по категории контакта в режиме `process` |
| `--search` | Поисковый запрос по имени в режиме `analyze` |
| `--domain` | Фильтрация или ограничение статистики по домену электронной почты |
| `-v`, `--verbose` | Включение подробных сообщений `DEBUG` в консоли |
| `-h`, `--help` | Вывод справки |

## Примеры запуска

Команды ниже выполняются из корневой папки проекта после активации `.venv` и настройки `PYTHONPATH`.

**1. Показать справку:**

```bash
python main.py --help
```

**2. Отфильтровать контакты по категории:**

```bash
python main.py -i data/contacts.json -o data/output.json -m process --category работа
```

**3. Отфильтровать контакты по почтовому домену:**

```bash
python main.py -i data/contacts.json -o data/output.json -m process --domain example.com
```

**4. Найти контакты по имени:**

```bash
python main.py -i data/contacts.json -o data/output.json -m analyze --search Иван
```

**5. Получить статистику по доменам:**

```bash
python main.py -i data/contacts.json -o data/output.json -m stats
```

**6. Включить подробное логирование:**

```bash
python main.py -i data/contacts.json -o data/output.json -m process --category работа --verbose
```

### Демонстрационный Bash-скрипт

В Linux из корня проекта:

```bash
bash examples/demo_usage.sh
```

Скрипт показывает справку и последовательно запускает режимы `process`, `analyze` и `stats`. Его можно выполнить через `bash`, поэтому отдельная настройка executable-бита не требуется.

## Тестирование

Запустить все тесты:

```bash
python -m unittest discover -s tests -v
```

Запустить тесты с измерением покрытия:

```bash
python -m coverage erase
python -m coverage run --source=contactscli -m unittest discover -s tests -v
python -m coverage report -m
```

Последняя проверка на университетском Linux: **38 тестов пройдены, покрытие пакета `contactscli` — 95%**. Покрытие измерялось для `src/contactscli`; `main.py` и скрипты профилирования в этот показатель не входят.

## Профилирование и оптимизация

Запуск профилирования через `cProfile`:

```bash
python profile_cprofile.py
```

Результат записывается в `data/profile_cprofile.txt`. Скрипт выполняет по 1000 запусков каждого режима и сохраняет топ-5 функций по накопленному времени.

Сравнение времени работы режимов через `timeit`:

```bash
python profile_timeit.py
```

Сравнение двух вариантов подсчёта почтовых доменов:

```bash
python benchmark_optimization.py
```


## Коды завершения

| Код | Значение |
|---:|---|
| `0` | Успешное выполнение |
| `1` | Ошибка чтения входного файла |
| `2` | Ошибка записи выходного файла |
| `3` | Ошибка формата данных или обработки контактов |

## Лицензия

Проект распространяется на условиях лицензии MIT. Полный текст находится в файле `LICENSE`.
