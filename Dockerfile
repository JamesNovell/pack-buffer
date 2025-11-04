FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy your whole project including /app folder
COPY . .

EXPOSE 8100

# file is app/pack_buffer.py so module path = app.pack_buffer
CMD ["uvicorn", "app.pack_buffer:app", "--host", "0.0.0.0", "--port", "8100"]

