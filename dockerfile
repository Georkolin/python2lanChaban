FROM python:3.11-slim
WORKDIR /Chaban_A_A
COPY main.py .
COPY condition.txt .
RUN pip install --no-cache-dir -r condition.txt
CMD ["python", "main.py"]
