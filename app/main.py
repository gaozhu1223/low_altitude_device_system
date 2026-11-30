from fastapi import FastAPI
from app.routers.device import device_router

app = FastAPI(
    title="Low Altitude Device Management System",
    description="低空设备管理系统 API",
    version="1.0.0"
)

app.include_router(
    device_router,
    prefix="/devices",
    tags=["设备管理"]
)


@app.get("/")
def root():
    return {"message": "低空设备管理系统启动成功"}