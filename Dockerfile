FROM python:3.12-slim
ENV FLASK_ENV=production PYTHONUNBUFFERED=1 PORT=8080
WORKDIR /srv/cpi
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ app/
COPY run.py .
CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:$PORT --threads 4 --access-logfile - run:app"]
