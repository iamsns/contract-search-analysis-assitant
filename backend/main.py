from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.api.routes.router import router
from backend.core.database import engine, Base
from backend.models.document import Document
from backend.models.document_chunk import DocumentChunk
from backend.core.exception_handlers import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()
    
    
app = FastAPI(lifespan=lifespan)

# Register global exception handlers
register_exception_handlers(app)


app.include_router(router=router)


@app.get("/health")
def health():
    return {"status": "healthy"}
