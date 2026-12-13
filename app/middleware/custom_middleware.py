import time


async def request_middleware(request, call_next):

    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    response.headers["X-Process-Time"] = str(process_time)

    print(
        f"{request.method} {request.url.path} "
        f"- {process_time:.4f}s"
    )

    return response