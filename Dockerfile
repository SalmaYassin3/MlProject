FROM python:3.14-slim

WORKDIR /app

COPY requirements-docker.txt .

RUN pip install --no-cache-dir -r requirements-docker.txt

COPY setup.py .

COPY requirements.txt .

COPY src/ ./src/

RUN pip install --no-cache-dir -e .

COPY backend/ ./backend/

COPY notebook/models/ ./notebook/models/

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
