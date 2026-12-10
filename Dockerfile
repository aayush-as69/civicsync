FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run as a non-root user; public/uploads/issues is where local-development photos land.
RUN useradd --create-home appuser \
    && mkdir -p /app/public/uploads/issues \
    && chown -R appuser:appuser /app/public/uploads
USER appuser

EXPOSE 8000
# BOOTSTRAP_DB=true creates the schema + demo data on an empty hosted database
# (see scripts/bootstrap_db.py); it is a no-op once the schema exists.
CMD ["sh", "-c", "if [ \"$BOOTSTRAP_DB\" = \"true\" ]; then python scripts/bootstrap_db.py || echo 'bootstrap_db failed; starting anyway'; fi; exec gunicorn -c gunicorn.conf.py app:app"]
