FROM python:3.10-slim

RUN apt-get update

RUN apt-get -y install pkg-config python3-dev default-libmysqlclient-dev build-essential unixodbc unixodbc-dev


WORKDIR /src

COPY ./requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8005

CMD ["uvicorn", "src.run_app:app", "--host", "0.0.0.0", "--port", "8005"]
