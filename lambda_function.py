"""Serve a demo status page and its read-only API through API Gateway."""

import json
from pathlib import Path

STATUSES = {
    "office-wifi": ("Office Wi-Fi", "Operational", "No active incident in this demo."),
    "payroll": ("Payroll portal", "Degraded", "The demo simulates slow page loads."),
    "projector": ("Conference room projector", "Investigating", "The demo simulates an HDMI display issue."),
}
PAGE = Path(__file__).with_name("index.html").read_text(encoding="utf-8")


def response(status, body, content_type="application/json; charset=utf-8"):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": content_type,
            "Cache-Control": "no-store",
            "X-Content-Type-Options": "nosniff",
        },
        "body": body,
    }


def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method")
    path = event.get("rawPath")
    if method != "GET":
        result = response(405, json.dumps({"error": "Only GET is supported."}))
        result["headers"]["Allow"] = "GET"
        return result
    if path == "/":
        return response(200, PAGE, "text/html; charset=utf-8")
    if path != "/api/status":
        return response(404, json.dumps({"error": "Route not found."}))

    params = event.get("queryStringParameters") or {}
    service = params.get("service", "office-wifi")
    if service not in STATUSES:
        return response(400, json.dumps({"error": "Choose a listed service."}))

    name, status, detail = STATUSES[service]
    return response(200, json.dumps({
        "service": name,
        "status": status,
        "detail": detail,
        "demo": True,
    }))
