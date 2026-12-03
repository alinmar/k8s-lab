FROM python:3.13-slim
RUN pip install --no-cache-dir prometheus-client
WORKDIR /app
COPY main.py .
USER 10001
CMD ["python", "main.py"]
