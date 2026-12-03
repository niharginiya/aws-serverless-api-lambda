# API Test Commands

Base URL: `https://<api-id>.execute-api.ap-south-1.amazonaws.com`

## Windows PowerShell (curl.exe)

```powershell
# 1. GET root: expect 200
curl.exe -i "https://<api-id>.execute-api.ap-south-1.amazonaws.com/"

# 2. GET /items: expect 200
curl.exe -i "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items"

# 3. POST valid JSON: expect 201
curl.exe -i -X POST "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items" `
  -H "Content-Type: application/json" `
  -d '{\"name\":\"serverless-api-test\",\"status\":\"active\"}'

# 4. POST invalid JSON: expect 400
curl.exe -i -X POST "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items" `
  -H "Content-Type: application/json" `
  -d '{invalid-json'
```

## Linux / macOS / Git Bash

```bash
curl -i "https://<api-id>.execute-api.ap-south-1.amazonaws.com/"
curl -i "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items"

curl -i -X POST "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"serverless-api-test","status":"active"}'

curl -i -X POST "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items" \
  -H "Content-Type: application/json" \
  -d '{invalid-json'
```

## Expected results

| # | Request | Status | Body |
|---|---|---|---|
| 1 | `GET /` | 200 OK | `{"status": "ok", "message": "Serverless API is running", "method": "GET", "path": "/"}` |
| 2 | `GET /items` | 200 OK | `{"status": "ok", "message": "Serverless API is running", "method": "GET", "path": "/items"}` |
| 3 | `POST /items` (valid JSON) | 201 Created | `{"message": "Resource created", "data": {"name": "serverless-api-test", "status": "active"}}` |
| 4 | `POST /items` (invalid JSON) | 400 Bad Request | `{"error": "Invalid JSON payload"}` |
