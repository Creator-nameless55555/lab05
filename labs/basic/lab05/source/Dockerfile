# Этап 1: Сборка зависимостей (Builder)
FROM python:3.11-slim AS builder
# Используем /app как временную папку для сборки
WORKDIR /app

# Копируем файл с зависимостями
COPY requirements.txt . 

# Собираем пакеты во временную директорию /wheels
RUN pip install --upgrade pip && \
    pip wheel --wheel-dir=/wheels -r requirements.txt

# Этап 2: Финальный образ
FROM python:3.11-slim
# Устанавливаем рабочую директорию /hello (как в вашем логе сборки)
WORKDIR /hello

# Копируем собранные пакеты из первого этапа
COPY --from=builder /wheels /wheels
COPY requirements.txt . 

# Устанавливаем зависимости из локальных архивов
RUN pip install --no-index --find-links=/wheels -r requirements.txt

# Копируем исходный код приложения
COPY hello.py .

# --- БЛОК БЕЗОПАСНОСТИ (Пункт 10) ---
# Создаем непривилегированного пользователя
RUN useradd -m appuser && \
    chown -R appuser:appuser /hello

# Переключаемся на этого пользователя
USER appuser
# ------------------------------------

# Настройка переменных окружения
ENV PYTHONUNBUFFERED=1
ENV USER=appsec_student
ENV HOSTNAME=lab_container

# Запуск приложения
CMD ["python", "hello.py"]
