# Домашние работы к разделу 8 Docker

## Описание проекта:

Проект на Django + DRF: курсовая платформа с задачами Celery
(рассылка писем об обновлении курса, деактивация пользователей).
Инфраструктура поднимается одной командой через Docker Compose.

## Установка:

1. Клонируйте репозиторий:

   git clone https://github.com/Immortal13021988/DRF_Project1

2. Создайте файл ".env" в корне проекта, используя файл ".env.sample"

3. Введите команды по очереди в консоли для сборки и запуска приложения:

docker compose build

docker compose up

При запуске применяются миграции, автоматически создается суперюзер, поднимаются web, db, redis, celery и celery-beat.

## Использование:

1. Сайт: http://localhost:8000
2. Админка: http://localhost:8000/admin/
3. Логи сервисов: docker compose logs -f web celery

## Остановка

docker compose down




