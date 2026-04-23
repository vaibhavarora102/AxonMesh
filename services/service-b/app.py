from fastapi import FastAPI, Request
import logging
import time
import random

app = FastAPI()

logging.basicConfig(
    filename="service-b.log",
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
    if random.random() < 0.5:
        logging.info("Health check OK")
        return {"status": "ok"}
    else:
        logging.error("Health check FAILED")
        return {"status": "error"}

@app.get("/")
def root():
    if random.random() < 0.5:
        logging.warning("Simulating slow response")
        time.sleep(5)
    logging.info("Root endpoint hit")
    return {"message": "Service B behaving weirdly"}