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
