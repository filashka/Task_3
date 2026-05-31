# Задание 3: Stellar Burgers UI tests

Автотесты для веб-приложения Stellar Burgers.

Стенд: [https://qa-stellarburgers.education-services.ru/](https://qa-stellarburgers.education-services.ru/)

## Структура проекта

```text
helpers/    - API-клиент и генерация тестовых данных
locators/   - локаторы для страниц и общих элементов
pages/      - page object'ы и базовые страницы
tests/      - UI-тесты
allure_results/  - отчеты Allure для двух браузеров
```

## Запуск

```bash
pip install -r requirements.txt
pytest --browser=all --alluredir=allure_results
```

Запуск в одном браузере:

```bash
pytest --browser=chrome --alluredir=allure_results/chrome-results
pytest --browser=firefox --alluredir=allure_results/firefox-results
```

Headless-режим:

```bash
pytest --browser=all --headless --alluredir=allure_results
```

Отчёт Allure:

```bash
allure serve .\allure_results\firefox-results\
allure serve .\allure_results\chrome-results\
```
