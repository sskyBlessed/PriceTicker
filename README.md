# Price Ticker Backend

Backend-сервис для хранения и получения ценовых тиков (price ticks) по тикерам с поддержкой временных фильтров, асинхронной обработкой и фоновыми задачами через Celery.

---

## 📦 Стек технологий

* **Python 3.11**
* **FastAPI** — HTTP API
* **PostgreSQL** — основная БД
* **SQLAlchemy (async)** — ORM
* **Pydantic v2** — схемы данных
* **Celery + Redis** — фоновые задачи и планировщик
* **Docker & Docker Compose** — разворачивание
* **Poetry** — управление зависимостями

---

## 🚀 Быстрый старт

### 1️⃣ Клонирование репозитория

```bash
git clone https://gitlab.com/sskyBlessed/PriceTicker.git
cd backend
```

---

### 2️⃣ Переменные окружения

Создайте файл `.env` в корне проекта:

```env
POSTGRES_DB=postgres
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_PORT=5432

REDIS_HOST=redis
REDIS_PORT=6379

ASYNC_DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5433/postgres
```

---

### 3️⃣ Запуск через Docker Compose

```bash
docker-compose up --build
```

Поднимутся сервисы:

* backend (FastAPI)
* PostgreSQL
* Redis
* Celery worker
* Celery beat

---

### 4️⃣ Swagger / OpenAPI

После запуска API документация доступна по адресу:

```
http://localhost:8000/docs
```

---


## 🎨 Форматирование и линтинг

Используемые инструменты:

* **black** — форматирование
* **isort** — сортировка импортов
* **flake8** — статический анализ

Запуск:

```bash
isort .
black .
flake8
```

---

## 📁 Структура проекта

```text
backend/
├── app/            # FastAPI приложение (роутеры, сервисы, схемы)
│   ├──celery/      # Конфигурация Celery и фоновые задачи
├── alembic/        # Миграции БД
├── scripts/        # Скрипты запуска
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

---

## 🧠 Design Decisions

### 1️⃣ Асинхронная архитектура

FastAPI + async SQLAlchemy выбраны для:

* высокой пропускной способности
* неблокирующей работы с БД
* корректной интеграции с httpx и pytest-anyio

---

### 2️⃣ Разделение слоёв

Проект следует принципу **Clean Architecture**:

* **routers** — HTTP слой
* **services** — бизнес-логика
* **crud** — доступ к данным

Это упрощает:

* тестирование
* сопровождение
* масштабирование

---

### 3️⃣ Создание и применение миграций вручную

Миграции базы данных создаются и применяются вручную с использованием **Alembic**.

Автоматическое создание или применение миграций при старте приложения намеренно не используется, так как:

* изменения схемы базы данных должны быть явными и контролируемыми;

* ручной подход снижает риск некорректных изменений в production;

* такой workflow соответствует best practices backend-разработки.

Ожидаемый процесс работы с миграциями:

* Изменение моделей SQLAlchemy

* Создание миграции (alembic revision)

* Проверка миграции

* Применение (alembic upgrade head)

---


### 4️⃣ UUID как первичный ключ

Использование UUID4 для `id`:

* безопаснее для публичных API
* исключает предсказуемость идентификаторов
* удобно при распределённых системах

---

### 5️⃣ Docker-first подход

Проект полностью воспроизводим через Docker:

* одинаковое окружение для dev / test / prod
* минимальные зависимости на хост-системе
* упрощённый деплой

---

## 📌 Возможные улучшения

* Добавить pre-commit hooks
* Вынести настройки в Pydantic Settings
* Добавить интеграционные тесты
* Добавить Prometheus / OpenTelemetry

---

## 👤 Автор

Проект выполнен в рамках технического задания.

---

Если возникнут вопросы по архитектуре или разворачиванию — см. README или Swagger-документацию.
