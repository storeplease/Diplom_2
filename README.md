# Задание 2: API

Тесты для API Stellar Burgers.

### Запуск тестов

```bash
pip install -r requirements.txt
pytest tests/ -v
```

### Allure-отчёт

```bash
pytest --alluredir=allure-results tests/
```

### Структура

- `tests/` — тесты, разделённые по эндпоинтам
- `conftest.py` — фикстуры (регистрация, удаление пользователя)
- `data.py` — URL, эндпоинты, константы
- `allure-results/` — отчёт Allure
