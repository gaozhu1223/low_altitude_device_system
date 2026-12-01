
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.device import Device
from app.schemas.device import DeviceCreate, DeviceResponse, DeviceListResponse



device_router = APIRouter()


# 查询所有设备
@device_router.get("/", response_model=DeviceListResponse)
def get_devices(
    page: int = Query(default=1, ge=1, description="页码"),
    page_size: int = Query(default=10, ge=1, le=100, description="每页数量"),
    db: Session = Depends(get_db)
):
    # 计算需要跳过的数据条数
    offset = (page - 1) * page_size

    # 查询设备总数
    total = db.query(Device).count()

    # 查询当前页的设备
    devices = (
        db.query(Device)
        .order_by(Device.id.asc())
        .offset(offset)
        .limit(page_size)
        .all()
    )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": devices
    }


# 新增设备
@device_router.post("/", response_model=DeviceResponse, status_code=201)
def create_device(
    device: DeviceCreate,
    db: Session = Depends(get_db)
):
    # 检查设备编号是否已经存在
    existing_device = db.query(Device).filter(
        Device.device_code == device.device_code
    ).first()

    if existing_device:
        raise HTTPException(
            status_code=400,
            detail="设备编号已经存在"
        )

    # 创建 ORM 对象
    new_device = Device(
        device_code=device.device_code,
        device_name=device.device_name
    )

    # 保存到数据库
    db.add(new_device)
    db.commit()
    db.refresh(new_device)

    return new_device



# 根据 ID 查询单个设备
@device_router.get("/{device_id}", response_model=DeviceResponse)
def get_device(
    device_id: int,
    db: Session = Depends(get_db)
):
    device = db.query(Device).filter(
        Device.id == device_id
    ).first()

    if device is None:
        raise HTTPException(
            status_code=404,
            detail="设备不存在"
        )

    return device


# 修改设备信息
@device_router.put("/{device_id}", response_model=DeviceResponse)
def update_device(
    device_id: int,
    device_data: DeviceCreate,
    db: Session = Depends(get_db)
):
    # 根据 ID 查询设备
    device = db.query(Device).filter(
        Device.id == device_id
    ).first()

    if device is None:
        raise HTTPException(
            status_code=404,
            detail="设备不存在"
        )

    # 检查新的设备编号是否被其他设备使用
    existing_device = db.query(Device).filter(
        Device.device_code == device_data.device_code,
        Device.id != device_id
    ).first()

    if existing_device:
        raise HTTPException(
            status_code=400,
            detail="设备编号已经被其他设备使用"
        )

    # 更新设备字段
    device.device_code = device_data.device_code
    device.device_name = device_data.device_name

    # 提交修改
    db.commit()
    db.refresh(device)

    return device


# 删除设备

@device_router.delete("/{device_id}")
def delete_device(device_id: int, db: Session = Depends(get_db)):
    # 根据设备 ID 查询设备
    device = (
        db.query(Device)
        .filter(Device.id == device_id)
        .first()
    )

    # 如果设备不存在，返回 404
    if device is None:
        raise HTTPException(
            status_code=404,
            detail="设备不存在"
        )

    # 删除设备
    db.delete(device)
    db.commit()

    return {
        "message": "设备删除成功",
        "device_id": device_id
    }
