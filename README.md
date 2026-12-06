# КТ2: API сервиса онлайн-записи к врачу в Docker

Автор: Abdulatipov, группа 3П2

## Сборка
docker build -t kt2-api .

cp config/app.env.example config/app.env

## Запуск
docker run -d --name kt2 -p 8080:3000 --env-file config/app.env kt2-api

## Проверка
- curl http://localhost:8080/health
- curl http://localhost:8080/errors
- curl http://localhost:8080/appointments
- docker ps
- docker logs kt2
