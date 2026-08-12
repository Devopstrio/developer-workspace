FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y gcc sqlite3 && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml .
RUN pip install .

COPY src/ src/

CMD ["python", "src/devportal/main.py"]
