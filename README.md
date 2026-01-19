# HTTP debug server

This is a simple HTTP debug server implemented in Python. It listens for incoming HTTP requests and responds with detailed information about the request, including headers, method, path, and body.

Also it contains two additional useful endpoints:

`- /reponse/code/[code_number]` - the server will respond with the specified status code from the path parameter
- `/sleep/[seconds]` - the server will wait for the specified number of seconds and then respond with ok status

## Logging

The server logs each request to the standard out. It logs request method, hostname, and path. When `DEBUG` logging is enabled it also includes request  headers, and body.

## Running Locally

To run the server locally without Docker:

1. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
python server.py
```

The server will start on port 8080 by default. You can customize the port and log level using environment variables:

```bash
PORT=3000 LOG_LEVEL=DEBUG python server.py
```

To deactivate the virtual environment when done:
```bash
deactivate
```

## Docker

### Building the Docker Image

To build the Docker image locally:

```bash
docker build -t http-debug-server .
```

### Running with Docker

Run the pre-built image:

```bash
docker run -it jknetl/http-debug-server
```

Or run your locally built image:

```bash
docker run -p 8080:8080 http-debug-server
```

With custom configuration:

```bash
docker run -e PORT=3000 -e LOG_LEVEL=DEBUG -p 3000:3000 http-debug-server
```
