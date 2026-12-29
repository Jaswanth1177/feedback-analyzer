FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
COPY . .
CMD ["fastapi", "run", "main.py", "--port", "8000"]