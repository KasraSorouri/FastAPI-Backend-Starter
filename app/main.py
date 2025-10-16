from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.configs import settings
from app.core.events import start_application, stop_application

from app.routes import api_router

def create_application() -> FastAPI:

    application = FastAPI()

    application.add_middleware(
        CORSMiddleware,
        allow_origins= settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.add_event_handler("startup", start_application)
    application.add_event_handler("shutdown", stop_application)

    application.include_router(api_router, prefix="/api")

    @application.get("/")
    async def read_root():
        return {"message": "Welcome to the AI Tutor Backend!"}

    @application.get("/health")
    async def health_check():
        return {"status": "ok"}

    return application

app = create_application()