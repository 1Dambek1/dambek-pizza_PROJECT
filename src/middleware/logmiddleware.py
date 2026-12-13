


import time
import uuid

from loguru import logger
from fastapi import Request

logger.add(
 "logs/log{time:YYYY-MM-DD}.log"
)

async def my_middleware(request:Request, call_next):
 request_id = str(uuid.uuid4())
 start = time.time()
 logger.info(
  "Request {} {} {}",
  request.method,
  request.url.path,
  request_id
 )
 try:
  response = await call_next(request)
 except:
  logger.exception("request failed")
  raise
 logger.info(
  "Response {} {} {}",
  response.status_code,
  time.time()-start,
  request_id
 )
 response.headers["Request-ID"] = request_id
 return response
