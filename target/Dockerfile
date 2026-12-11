FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download the embedding model now, so it is already inside the image
RUN python -c "import chromadb; c = chromadb.EphemeralClient(); col = c.create_collection('warmup'); col.add(ids=['1'], documents=['warmup'])"

COPY . .

CMD ["sh", "-c", "python ingest.py && uvicorn api:app --host 0.0.0.0 --port 8000"]
