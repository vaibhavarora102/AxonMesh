from fastapi import FastAPI, Request
import logging
import time

app = FastAPI()

logging.basicConfig(
    filename="service-a.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    duration = time.time() - start_time
    logging.info(f"{request.method} {request.url} - {response.status_code} - {duration:.2f}s")
    
    return response

@app.get("/health")
def health():
    logging.info("Health check OK")
    return {"status": "ok"}

@app.get("/")
def root():
    logging.info("Root endpoint hit")
    return {"message": "Service A is running fine"}