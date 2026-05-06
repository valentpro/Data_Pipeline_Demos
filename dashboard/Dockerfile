FROM python:3.11-slim
WORKDIR /app
COPY shared/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY dashboard/ ./dashboard
WORKDIR /app/dashboard
CMD ["python", "app.py"]
