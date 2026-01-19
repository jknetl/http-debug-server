# HTTP debug server

This is a simple HTTP debug server implemented in Python. It listens for incoming HTTP requests and responds with detailed information about the request, including headers, method, path, and body.

Also it contains two additional useful endpoints:

`- /reponse/code/[code_number]` - the server will respond with the specified status code from the path parameter
- `/sleep/[seconds]` - the server will wait for the specified number of seconds and then respond with ok status

## Logging

The server logs each request to the standard out. It logs request method, hostname, and path. When `DEBUG` logging is enabled it also includes request  headers, and body.

## Distribution

The server is distributed as dockerfile and it can be run using:

```bash
docker run -it jknetl/http-debug-server
```
