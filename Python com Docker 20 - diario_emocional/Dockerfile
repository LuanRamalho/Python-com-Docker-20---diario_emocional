FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN python -m textblob.download_corpora

EXPOSE 5000

CMD ["python", "app/main.py"]
