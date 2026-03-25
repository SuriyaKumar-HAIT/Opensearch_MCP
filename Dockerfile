FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and scripts
COPY src/ /app/src/
COPY ingest_data.py /app/

# Expose port for MCP HTTP transport
EXPOSE 3001

# Environment variables
ENV OPENSEARCH_NODE=http://opensearch-node:9200
ENV MCP_PORT=3001

# Command to run the server in Streamable HTTP mode for Open WebUI MCP compatibility
CMD ["fastmcp", "run", "src/server.py", "--transport", "http", "--port", "3001", "--host", "0.0.0.0"]
