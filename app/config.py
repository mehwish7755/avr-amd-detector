import os
AMD_TIMEOUT_MS = int(os.getenv("AMD_TIMEOUT_MS", "3000"))
MAX_CONCURRENCY = int(os.getenv("MAX_CONCURRENCY", "4"))
RESULT_WEBHOOK_URL = os.getenv("RESULT_WEBHOOK_URL", "")
