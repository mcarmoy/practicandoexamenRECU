FROM python:3.11
WORKDIR /ejercicio6
COPY . .
RUN useradd -m myuser
USER myuser
CMD ["python", "app.py"]