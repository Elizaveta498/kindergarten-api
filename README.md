# API частного детского сада

REST API на Django REST Framework.

## Реализовано:
- 3 связанные таблицы (Group, Child, Attendance)
- CRUD операции (ModelViewSet)
- JWT-аутентификация (SimpleJWT)
- Пагинация (PageNumberPagination, 10 элементов)
- Swagger документация с кнопкой Authorize (drf-yasg)
- Настроен CORS для интеграции с фронтендом

## Запуск:
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
