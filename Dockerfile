FROM python:3.10

WORKDIR /app

# Copiar o requirements.txt e instalar as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar o código da aplicação
COPY . .

# Configurações para o Django e Celery
ENV DJANGO_SETTINGS_MODULE=system.settings  
ENV PYTHONUNBUFFERED=1

# Expor a porta do Django (8000)
EXPOSE 8000

# Rodar o Django server por padrão
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]






# USANDO CELERY, BEAT E WORKER COM REDIS