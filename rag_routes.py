from fastapi import APIRouter
import sys
import os
from rq_client import queue

router = APIRouter(
    prefix='/api'
)

@router.post("/chat")
async def chat_endpoint(query: str):
   job = queue.enqueue('retrieval_phase.process_query', query)
   return {"status": "queued", "job_id": job.id}

@router.get("/result")
async def get_reslut(job_id: str):
    job = queue.fetch_job(job_id=job_id)
    result = job.return_value()

    return {"result": result}
