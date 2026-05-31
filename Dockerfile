FROM python:3.12

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app

ENV ADMIN_PASSWORD=fake-admin-password-for-review-only
ENV WEBHOOK_SECRET=fake-webhook-secret-for-review-only
ENV REQUEST_TIMEOUT_SECONDS=1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
