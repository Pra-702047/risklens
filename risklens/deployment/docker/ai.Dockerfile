# Standalone AI service image -- only needed if/when the AI layer is split
# out from the backend into its own deployed service (see architecture.md
# "premature microservice-splitting" note). Not used in docker-compose.yml
# at MVP; kept here for the V2/V3 scaling path.
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "gateway.py"]
