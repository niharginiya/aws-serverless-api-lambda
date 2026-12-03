# ⚡ AWS Serverless API (AWS Lambda)

**A serverless REST-style API built with AWS Lambda and Amazon API Gateway (HTTP API)**

![AWS](https://img.shields.io/badge/AWS-Lambda-orange?logo=awslambda&logoColor=white)
![API Gateway](https://img.shields.io/badge/API%20Gateway-HTTP%20API-purple)
![Region](https://img.shields.io/badge/Region-ap--south--1%20(Mumbai)-blue)
![Language](https://img.shields.io/badge/Python-Lambda-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 👤 Intern Details

| Field | Details |
|---|---|
| **Intern ID** | CIS266 |
| **Full Name** | Nihar Giniya |
| **No. of Weeks** | 4 (02 December 2026 to 30 December 2026) |
| **Project Name** | Serverless API (AWS Lambda) |
| **Project Scope** | Build a serverless API using an AWS Lambda function written in Python and expose it over HTTPS through Amazon API Gateway. The API answers GET requests with a status response, accepts JSON through POST requests and returns proper HTTP status codes (200, 201 and 400). |
| **Internship** | Cloud Computing Internship, CodTech IT Solutions |

---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Objectives](#-objectives)
3. [Architecture](#-architecture)
4. [Technologies Used](#-technologies-used)
5. [Project Structure](#-project-structure)
6. [Source Code](#-source-code)
7. [Step-by-Step Implementation](#-step-by-step-implementation)
8. [API Reference](#-api-reference)
9. [Testing and Verification](#-testing-and-verification)
10. [Troubleshooting](#-troubleshooting)
11. [Security Considerations](#-security-considerations)
12. [Cleanup](#-cleanup)
13. [Key Learnings](#-key-learnings)
14. [Conclusion](#-conclusion)

---

## 📖 Project Overview

This project builds an API without managing any server. An **AWS Lambda** function runs the code on demand, and **Amazon API Gateway (HTTP API)** gives it a public HTTPS URL. Every request to the URL triggers the Lambda function, which reads the HTTP method, path and body from the event and returns a JSON response with a suitable status code.

You pay only when the function runs, and AWS handles scaling and servers.

## 🎯 Objectives

- Create a Lambda function in Python that returns JSON responses.
- Expose the function through an API Gateway HTTP API.
- Handle GET and POST requests in the same function.
- Validate input and return `400 Bad Request` for invalid JSON.
- Test the live API from the command line and capture the results.

## 🏗️ Architecture

```
   Client (curl / browser / Postman)
        │  HTTPS request
        ▼
 Amazon API Gateway (HTTP API: codtech-task2-http-api)
   Route: ANY /{proxy+}      Stage: $default (auto-deploy)
        │  Lambda proxy integration (payload v2)
        ▼
 AWS Lambda (codtech-serverless-api, Python)
        │
        ▼
 JSON response (200 / 201 / 400)
```

## 🛠️ Technologies Used

- **AWS Lambda**: serverless compute (Python)
- **Amazon API Gateway**: HTTP API with Lambda integration
- **AWS Management Console**
- **curl** (PowerShell `curl.exe`): API testing
- **JSON**: request and response format

## 📂 Project Structure

```
aws-serverless-api-lambda/
├── README.md
├── lambda/
│   └── lambda_function.py
├── documentation/
│   └── api-tests.md
└── screenshots/
    ├── 01_lambda_function_code.png
    ├── 02_lambda_function.png
    ├── 03_api_gateway_routes.png
    ├── 04_api_gateway_stage_url.png
    ├── 05_get_root_200.png
    ├── 06_get_items_200.png
    ├── 07_post_items_201.png
    └── 08_post_invalid_json_400.png
```

## 💻 Source Code

### `lambda/lambda_function.py`

```python
import json


def lambda_handler(event, context):
    # HTTP API (payload v2) sends the method in requestContext.http.method;
    # REST-style events use httpMethod, so both are supported.
    method = event.get("requestContext", {}).get("http", {}).get("method") or event.get(
        "httpMethod", "GET"
    )
    path = event.get("rawPath") or event.get("path", "/")

    if method == "POST":
        # Parse the JSON body. An empty body is treated as {}.
        try:
            body = json.loads(event.get("body") or "{}")
        except json.JSONDecodeError:
            return {
                "statusCode": 400,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"error": "Invalid JSON payload"}),
            }
        return {
            "statusCode": 201,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"message": "Resource created", "data": body}),
        }

    # Any other method (GET, etc.) returns a health/status response.
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(
            {
                "status": "ok",
                "message": "Serverless API is running",
                "method": method,
                "path": path,
            }
        ),
    }
```

**How it works**

1. API Gateway passes the request to Lambda as an `event`.
2. The function reads the HTTP method and path from the event.
3. For `POST`, it parses the JSON body. If parsing fails, it returns `400`. Otherwise it returns `201` with the received data.
4. For any other method, it returns `200` with a status message.

---

## 🚀 Step-by-Step Implementation

### Step 1: Create the Lambda function

1. Open the **AWS Lambda** console in `ap-south-1` (Mumbai) and click **Create function**.
2. Choose **Author from scratch**.
3. **Function name:** `codtech-serverless-api`. **Runtime:** Python.
4. Click **Create function**.

### Step 2: Add the function code

1. Open the **Code** tab and replace the contents of `lambda_function.py` with the code above.
2. Click **Deploy** and wait for the "Lambda Deployed" status.

![Lambda function code](screenshots/01_lambda_function_code.png)
![Lambda function overview](screenshots/02_lambda_function.png)

### Step 3: Create the API Gateway HTTP API

1. Open **API Gateway** and click **Create API** → **HTTP API** → **Build**.
2. **API name:** `codtech-task2-http-api`.
3. Add an **integration**: type **Lambda**, function `codtech-serverless-api`.
4. Configure the route `ANY /{proxy+}` so that every method and path is sent to the Lambda function.
5. Create the API.

![API Gateway routes](screenshots/03_api_gateway_routes.png)

### Step 4: Check the stage and get the Invoke URL

1. Open **Deploy → Stages**.
2. The `$default` stage has **Automatic deployment** enabled, so changes go live without a manual deploy.
3. Copy the **Invoke URL**: `https://<api-id>.execute-api.ap-south-1.amazonaws.com`.

![Stage and invoke URL](screenshots/04_api_gateway_stage_url.png)

### Step 5: Test the API

Run the commands from [`documentation/api-tests.md`](documentation/api-tests.md).

**Test 1: `GET /` returns 200 OK**

![GET root 200](screenshots/05_get_root_200.png)

**Test 2: `GET /items` returns 200 OK**

![GET items 200](screenshots/06_get_items_200.png)

**Test 3: `POST /items` with valid JSON returns 201 Created**

![POST items 201](screenshots/07_post_items_201.png)

**Test 4: `POST /items` with invalid JSON returns 400 Bad Request**

![POST invalid JSON 400](screenshots/08_post_invalid_json_400.png)

---

## 📡 API Reference

**Base URL:** `https://<api-id>.execute-api.ap-south-1.amazonaws.com`

| Method | Path | Description | Success status |
|---|---|---|---|
| GET | `/` or any path | Returns an API status message | 200 OK |
| POST | `/items` (or any path) | Accepts a JSON body and echoes it back | 201 Created |

**POST request example**

```bash
curl -i -X POST "https://<api-id>.execute-api.ap-south-1.amazonaws.com/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"serverless-api-test","status":"active"}'
```

**Response**

```json
{"message": "Resource created", "data": {"name": "serverless-api-test", "status": "active"}}
```

**Error response (invalid JSON, 400)**

```json
{"error": "Invalid JSON payload"}
```

This version does not use a database: the POST endpoint returns the data it received and does not store it.

---

## ✅ Testing and Verification

All tests were run on 03 December 2026 against the live invoke URL.

| # | Test | Expected result | Actual result | Status |
|---|---|---|---|---|
| 1 | `GET /` | 200 OK with status JSON | 200 OK | ✅ Passed |
| 2 | `GET /items` | 200 OK with status JSON | 200 OK | ✅ Passed |
| 3 | `POST /items` with valid JSON | 201 Created, data echoed | 201 Created | ✅ Passed |
| 4 | `POST /items` with invalid JSON | 400 Bad Request | 400 Bad Request | ✅ Passed |

## 🧰 Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `{"message":"Not Found"}` | Route does not match the path | Check the route (`ANY /{proxy+}`) and the stage name in the URL |
| `{"message":"Internal Server Error"}` | Error in the Lambda code or wrong response format | Open **Monitor → CloudWatch logs** for the function and read the error |
| Code change has no effect | Function not deployed | Click **Deploy** in the Lambda code editor |
| `400 Invalid JSON payload` on a valid request | Quotes are mangled by the shell | In PowerShell escape inner quotes as `\"` and use `curl.exe` |
| `curl` behaves oddly in PowerShell | `curl` is an alias for `Invoke-WebRequest` | Use `curl.exe` |

## 🔒 Security Considerations

- The route has **no authorizer**, so the API is public. This is acceptable for a demo that stores no data, but a real API should use IAM, a JWT authorizer or an API key.
- The function does not store or process sensitive data, and invalid input is rejected with a clear `400` response.
- Lambda runs with an IAM execution role limited to writing its own logs. No extra permissions were granted.
- API Gateway throttling and CloudWatch alarms can be added to protect against abuse.
- No access keys or passwords are stored in this repository, and the AWS account ID is hidden in the screenshots.

## 🧹 Cleanup

To avoid unwanted charges after the project:

1. API Gateway → select `codtech-task2-http-api` → **Actions → Delete**.
2. Lambda → select `codtech-serverless-api` → **Actions → Delete function**.
3. CloudWatch → **Log groups** → delete `/aws/lambda/codtech-serverless-api`.
4. IAM → **Roles** → delete the role that Lambda created for the function.

## 📚 Key Learnings

- How serverless computing works and why there is no server to manage.
- How API Gateway connects an HTTPS endpoint to a Lambda function.
- How the Lambda event is structured and how to read the method, path and body.
- How to return correct HTTP status codes (200, 201, 400) with JSON bodies.
- How to test APIs with `curl` and read response headers.
- Why even a demo API should have authentication and throttling before real use.

## 🏁 Conclusion

A working serverless API was built with AWS Lambda and API Gateway. It returns a status response on GET, accepts JSON on POST and rejects invalid input with a 400 error. The project gave hands-on experience with Lambda, HTTP APIs and API testing on AWS.

---

**Made by Nihar Giniya** | Intern ID: CIS266 | CodTech IT Solutions
