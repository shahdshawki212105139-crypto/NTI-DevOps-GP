FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN groupadd --system app && useradd --system --gid app --create-home app

COPY --chown=app:app . .

USER app

EXPOSE 3000

CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:3000", "app:app"]