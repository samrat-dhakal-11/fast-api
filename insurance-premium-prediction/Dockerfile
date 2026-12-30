# using pyhton 3.12 as base image 
FROM python:3.12-slim

# setting up the working directory
WORKDIR /app

# copying requirements and installing dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copying remaing application codes
COPY . .

# exposing application port
EXPOSE 8000

# command to start fast api application
CMD [ "uvicorn", "app:app", "--host", "0.0.0.0", "--port","8000" ]
