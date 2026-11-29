# Сайт Факультету природничих наук НаУКМА

## Запуск

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

На macOS/Linux замість `venv\Scripts\activate` використовуйте `source venv/bin/activate`.

Сторінки:

- `/` — головна
- `/programs/` — спеціальності
- `/departments/` — кафедри
- `/exchange/` — програми обміну
- `/admin/` — адмінка

## Перевірка відкату

```
python manage.py migrate exchange zero
python manage.py migrate
```
