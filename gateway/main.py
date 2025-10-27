# gateway/main.py
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
import requests
import os
from otel_config import init_tracer

init_tracer("gateway")

app = FastAPI()

AUTH_SERVICE_URL = os.getenv("AUTH_SERVICE_URL", "http://auth-service:8081")
ORDER_SERVICE_URL = os.getenv("ORDER_SERVICE_URL", "http://order-service:8082")

@app.api_route("/{path:path}", methods=["POST", "GET"])
async def proxy(request: Request, path: str):
    # Получаем заголовки от клиента (включая traceparent)
    headers = dict(request.headers)
    headers.pop("host", None)  # удаляем host, чтобы не мешал

    url = ""
    if path.startswith("auth"):
        url = f"{AUTH_SERVICE_URL}/{path}"
    elif path.startswith("order"):
        url = f"{ORDER_SERVICE_URL}/{path}"
    else:
        return JSONResponse({"error": "Not found"}, status_code=404)

    # Проксируем запрос
    resp = requests.request(
        method=request.method,
        url=url,
        headers=headers,
        data=await request.body(),
        timeout=10
    )

    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=dict(resp.headers)
    )