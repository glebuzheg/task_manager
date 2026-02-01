# Система управления задачами (Task Manager API)

Веб-приложение для управления задачами на **Django REST Framework** с JWT-авторизацией и документацией API (Swagger / Redoc).

## Возможности

- **Задачи:** создание, редактирование, удаление
- **Назначение:** назначение задач другим пользователям (`assignee_id`)
- **Статус:** отметка задачи как выполненной (`POST /api/tasks/<id>/complete/`)
- **Комментарии:** добавление, редактирование и удаление комментариев к задаче
- **Авторизация:** JWT (access + refresh токены)
- **Документация API:** Swagger UI и ReDoc

## Технологии

- Python 3.11+
- Django 5.x, Django REST Framework
- djangorestframework-simplejwt (JWT)
- drf-yasg (Swagger/Redoc)
- django-filter
- **Менеджер зависимостей:** [uv](https://github.com/astral-sh/uv)
- БД: SQLite (по умолчанию)

## Требования

- Python 3.11 или выше
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (рекомендуется) или pip

## Установка и запуск

### С помощью uv

```bash
cd task_manager
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Приложение будет доступно по адресу: **http://127.0.0.1:8000/**

### Без uv (pip)

```bash
cd task_manager
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # Linux/macOS
pip install django djangorestframework djangorestframework-simplejwt drf-yasg django-filter
python manage.py migrate
python manage.py runserver
```

## Документация API

После запуска сервера:

- **Swagger UI:** http://127.0.0.1:8000/swagger/
- **ReDoc:** http://127.0.0.1:8000/redoc/
- **Схема JSON:** http://127.0.0.1:8000/swagger.json

В Swagger для авторизованных запросов нажмите **Authorize** и введите: `Bearer <ваш_access_токен>`.

## Эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/auth/register/` | Регистрация (username, email, password) |
| POST | `/api/auth/token/` | Получение JWT (access + refresh) |
| POST | `/api/auth/token/refresh/` | Обновление access по refresh |
| GET, POST | `/api/tasks/` | Список задач, создание задачи |
| GET, PUT, PATCH, DELETE | `/api/tasks/<id>/` | Детали, обновление, удаление задачи |
| POST | `/api/tasks/<id>/complete/` | Отметить задачу как выполненную |
| GET, POST | `/api/tasks/<id>/comments/` | Список и создание комментариев |
| GET, PUT, PATCH, DELETE | `/api/tasks/<id>/comments/<comment_id>/` | Детали, обновление, удаление комментария |

Все эндпоинты кроме регистрации и получения/обновления токена требуют заголовок:  
`Authorization: Bearer <access_token>`.

## Запуск тестов

```bash
cd task_manager
uv sync --extra dev   # установить pytest и pytest-django
uv run pytest tasks_app/tests/ -v
```

Или с pip:

```bash
pip install pytest pytest-django
pytest tasks_app/tests/ -v
```

Переменная окружения `DJANGO_SETTINGS_MODULE=config.settings` задаётся в `pyproject.toml` для pytest.

## Структура проекта

```
task_manager/
├── config/              # Настройки Django (settings, urls, wsgi)
├── tasks_app/           # Приложение
│   ├── enums.py         # Перечисления (TaskStatus и др.)
│   ├── models/          # Модели по модулям
│   │   ├── task.py      # Task
│   │   └── comment.py   # Comment
│   ├── users/           # Модуль пользователей (регистрация, JWT)
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── tasks/           # Модуль задач
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── comments/        # Модуль комментариев
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── admin.py
│   └── tests/
├── manage.py
├── pyproject.toml
└── README.md
```

## Стиль кода

Используется [Ruff](https://docs.astral.sh/ruff/) (PEP 8 и др.). Проверка:

```bash
uv run ruff check .
```

## Лицензия

MIT.
