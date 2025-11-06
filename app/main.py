from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.auth.routes import router as auth_router
from app.api.v1.super_admin.routes import router as super_admin_router
from app.api.v1.admin.routes import router as admin_router
from app.api.v1.supervisor.routes import router as supervisor_router
from app.api.v1.student.routes import router as student_router
from app.api.v1.visitor.routes import router as visitor_router

app = FastAPI(title=settings.APP_NAME, version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(super_admin_router)
app.include_router(admin_router)
app.include_router(supervisor_router)
app.include_router(student_router)
app.include_router(visitor_router)
