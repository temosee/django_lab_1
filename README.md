# Каталог книг

Django-приложение: каталог книг со списком, форматированием через собственные шаблонные теги и админкой.

## Стек
Python 3, Django 5.1, SQLite.

## Запуск
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures/books.json
python manage.py runserver
```
Открыть http://127.0.0.1:8000/

## Что внутри
- Модель `Book` с валидацией (год, цена).
- Свои шаблонные теги и фильтры: цена с рублём, склонение слов, возраст книги, статус наличия.
- Список книг карточками, наследование шаблонов, компоненты в `partials`.
- Админка: фильтры по жанру/году/наличию, поиск, редактирование цены и наличия прямо в списке.

Для доступа в админку создайте пользователя: `python manage.py createsuperuser`.
