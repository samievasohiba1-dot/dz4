# cleaning_kiki — minimal Django project skeleton

В проект включено:
- app `main` с моделью `Settings` (models.py)
- регистрация в admin (`admin.py`)
- view и шаблон `index.html` (views.py + templates)
- минимальные `manage.py` и настройки для SQLite

Как запустить (локально):
1. Установите зависимости:
   `pip install django`
2. Выполните миграции:
   `python manage.py migrate`
3. Создайте superuser:
   `python manage.py createsuperuser`
4. Запустите сервер:
   `python manage.py runserver`
5. Перейдите в admin: `/admin/` и добавьте запись Settings.
6. Откройте главную страницу `/` — данные из Settings будут отображены.

Поля модели `Settings` имеют `verbose_name`, а Meta содержит:
  verbose_name = "Настройка сайта"
  verbose_name_plural = "Настройки сайта"
