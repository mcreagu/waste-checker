FROM python:3.9-slim

WORKDIR /app

# Copy the script
COPY main.py .

# Run the script
CMD ["python", "-u", "main.py"]