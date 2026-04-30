# Этап 1: Сборка зависимостей
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt . 
# Собираем пакеты во временную директорию
RUN pip install --upgrade pip && pip wheel --wheel-dir=/wheels -r requirements.txt

# Этап 2: Финальный образ
FROM python:3.11-slim
WORKDIR /app

# Переносим зависимости из первого этапа
COPY --from=builder /wheels /wheels
COPY requirements.txt . 
RUN pip install --no-index --find-links=/wheels -r requirements.txt

# Копируем ваш обновленный скрипт
COPY hello.py .

# Переменные окружения для работы вашего скрипта
ENV PYTHONUNBUFFERED=1
ENV USER=appsec_student
ENV HOSTNAME=lab_container

# Запуск приложения
# Если хотите передать имя аргументом по умолчанию, можно написать: 
# CMD ["python", "hello.py", "Student"]
CMD ["python", "hello.py"]FROM python:3.11-slim AS builder
WORKDIR /hello
COPY requirements.txt .
RUN pip install --upgrade pip && pip wheel --wheel-dir=/wheels -r requirements.txt

FROM python:3.11-slim 
WORKDIR /hello
COPY --from=builder /wheels /wheels 
COPY requirements.txt .
RUN pip install --no-index --find-links=/wheels -r requirements.txt
COPY hello.py .

ENV PYTHONUNBUFFERED=1
CMD ["python", "hello.py"]
