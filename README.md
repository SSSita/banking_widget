Банковский виджет операций клиента
Проект предназначен для обработки и отображения банковских операций клиента. Включает функции для маскировки номеров карт и счетов, обработки данных операций и их тестирования.

📁 Структура проекта
text
banking_widget/
├── pyproject.toml          # Конфигурация линтеров и тестирования
├── .flake8                 # Конфигурация Flake8
├── .gitignore              # Игнорируемые файлы Git
├── src/                    # Исходный код проекта
│   ├── __init__.py
│   ├── masks.py           # Маскировка карт и счетов
│   ├── widget.py          # Виджет для работы с данными
│   └── processing.py      # Обработка операций
├── tests/                  # Тесты проекта
│   ├── __init__.py
│   ├── conftest.py        # Фикстуры для тестов
│   ├── test_masks.py      # Тесты модуля masks
│   ├── test_widget.py     # Тесты модуля widget
│   └── test_processing.py # Тесты модуля processing
├── main.py                # Основной скрипт для демонстрации
├── README.md              # Документация
├── requirements.txt       # Зависимости проекта
└── htmlcov/               # Отчет о покрытии тестами (генерируется)
🚀 Функциональность
Модуль masks
get_mask_card_number(card_number: int) -> str - маскирует номер карты в формате XXXX XX** **** XXXX

get_mask_account(account_number: int) -> str - маскирует номер счета в формате **XXXX

Модуль widget
mask_account_card(account_info: str) -> str - маскирует номер карты или счета в строке

get_date(date_string: str) -> str - преобразует дату из ISO в формат ДД.ММ.ГГГГ

Модуль processing
filter_by_state(operations: List[Dict], state: str) -> List[Dict] - фильтрует операции по состоянию

sort_by_date(operations: List[Dict], reverse: bool) -> List[Dict] - сортирует операции по дате

🔧 Установка и настройка
1. Клонирование репозитория
bash
git clone https://github.com/ваш-username/banking_widget.git
cd banking_widget
2. Создание виртуального окружения (рекомендуется)
bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
3. Установка зависимостей
bash
pip install -r requirements.txt
Содержимое файла requirements.txt:

text
pytest>=7.0.0
pytest-cov>=4.0.0
flake8>=6.0.0
mypy>=1.0.0
isort>=5.12.0
black>=23.0.0
💻 Использование
Пример работы с маскировкой карт:
python
from src.widget import mask_account_card

result = mask_account_card("Visa Platinum 7000792289606361")
print(result)  # Visa Platinum 7000 79** **** 6361
Пример обработки операций:
python
from src.processing import filter_by_state, sort_by_date

operations = [
    {'id': 1, 'state': 'EXECUTED', 'date': '2023-01-01'},
    {'id': 2, 'state': 'CANCELED', 'date': '2023-01-02'}
]

# Фильтрация по EXECUTED
executed_ops = filter_by_state(operations)
print(executed_ops)  # [{'id': 1, 'state': 'EXECUTED', 'date': '2023-01-01'}]

# Сортировка по убыванию даты
sorted_ops = sort_by_date(operations)
print(sorted_ops)  # [{'id': 2, ...}, {'id': 1, ...}]
Запуск демонстрации:
bash
python main.py
🧪 Тестирование
Запуск тестов
bash
# Запуск всех тестов с отчетом о покрытии
pytest

# Запуск тестов для конкретного модуля
pytest tests/test_masks.py -v
pytest tests/test_widget.py -v
pytest tests/test_processing.py -v

# Запуск с детальным отчетом о покрытии
pytest --cov=src --cov-report=html
Покрытие кода
После запуска тестов с генерацией HTML-отчета:

Откройте файл htmlcov/index.html в браузере

Увидите детальный отчет по покрытию кода тестами

Требуется покрытие не менее 80%

Структура тестов
tests/conftest.py - фикстуры с тестовыми данными

tests/test_masks.py - тесты для модуля masks

tests/test_widget.py - тесты для модуля widget

tests/test_processing.py - тесты для модуля processing

Фикстуры и параметризация
Тесты используют:

Фикстуры для подготовки тестовых данных

Параметризацию для тестирования разных сценариев

Классы тестов для группировки связанных тестов

Пример фикстур (из conftest.py):

python
@pytest.fixture
def sample_operations() -> List[Dict]:
    """Фикстура с операциями для тестирования."""
    return [
        {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
        {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
        {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    ]
🔍 Проверка качества кода
Запуск линтеров:
bash
# Проверка стиля кода
flake8 src/ tests/

# Проверка типов
mypy src/ tests/

# Форматирование импортов
isort .

# Автоматическое форматирование кода
black .
Конфигурация линтеров:
Проект использует:

Flake8 с максимальной длиной строки 88 символов

MyPy для статической проверки типов

isort для сортировки импортов

Black для форматирования кода

🌿 Работа с Git (GitFlow)
Ветки проекта:
main - стабильная версия

develop - ветка разработки

feature/* - ветки для новых функций

Пример создания ветки для задачи:
bash
# Создание ветки от develop
git checkout develop
git pull origin develop
git checkout -b feature/new_functionality

# После завершения работы
git add .
git commit -m "feat: добавлена новая функциональность"
git push origin feature/new_functionality

# Создание Pull Request в ветку develop
📊 Примеры входных/выходных данных
Для функции mask_account_card:
text
Вход: "Visa Platinum 7000792289606361"
Выход: "Visa Platinum 7000 79** **** 6361"

Вход: "Счет 73654108430135874305"
Выход: "Счет **4305"
Для функции get_date:
text
Вход: "2024-03-11T02:26:18.671407"
Выход: "11.03.2024"
Для функции filter_by_state:
python
# Вход:
operations = [
    {'id': 1, 'state': 'EXECUTED'},
    {'id': 2, 'state': 'CANCELED'}
]
filter_by_state(operations, 'EXECUTED')

# Выход:
[{'id': 1, 'state': 'EXECUTED'}]
📋 Требования
Python 3.7 или выше

Установленные зависимости (см. раздел "Установка")

🤝 Участие в разработке
Форкните репозиторий

Создайте ветку для новой функции (git checkout -b feature/amazing-feature)

Сделайте коммит изменений (git commit -m 'Add some amazing feature')

Запушьте ветку (git push origin feature/amazing-feature)

Откройте Pull Request

📄 Лицензия
Этот проект создан в рамках учебной программы SkyPro.

✨ Автор
Сергей Ситников