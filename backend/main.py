"""
Generic Web Agent entry point.
Agent only — no direct database access.
Connects to SAP and Salesforce via MCP servers.
"""
import asyncio
import sys

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.chat import router as chat_router
from routers.api_routes import router as api_router
from routers.pdf_routes import router as pdf_router
from routers.approvals import router as approvals_router
from salesforce.sf_routes import router as sf_router
from salesforce.sf_browser_routes import router as sf_browser_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(api_router)
app.include_router(pdf_router)
app.include_router(approvals_router)
app.include_router(sf_router)
app.include_router(sf_browser_router)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Generic Web Agent"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
