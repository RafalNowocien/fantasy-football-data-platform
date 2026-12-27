FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python -c "from src.fantasy_football.database import initialize_database; from src.fantasy_football.data_ingestion import ingest_data; initialize_database(); ingest_data()"

EXPOSE 8000

CMD ["uvicorn", "src.fantasy_football.main:app", "--host", "0.0.0.0", "--port", "8000"]