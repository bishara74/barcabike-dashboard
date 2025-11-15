
FROM python:3.11-slim as builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY data/ /app/data/
COPY process_data.py .

RUN python process_data.py



FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir solara plotly anywidget polars

COPY app.py .
COPY --from=builder /app/processed_data/ /app/processed_data/

EXPOSE 8765

CMD ["python", "-m", "solara", "run", "app.py", "--host=0.0.0.0"]