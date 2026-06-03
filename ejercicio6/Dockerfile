FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
RUN useradd -m myuser
USER myuser
CMD ["python", "app.py"]