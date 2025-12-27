import asyncio
from app.config import MAX_CONCURRENCY

semaphore = asyncio.Semaphore(MAX_CONCURRENCY)

async def acquire_slot():
    if semaphore.locked():
        return False
    await semaphore.acquire()
    return True

def release_slot():
    semaphore.release()
