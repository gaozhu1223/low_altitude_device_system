
from pydantic import BaseModel, ConfigDict, Field


class DeviceCreate(BaseModel):
    device_code: str = Field(
        min_length=1,
        max_length=50,
        description="设备编号"
    )

    device_name: str = Field(
        min_length=1,
        max_length=100,
        description="设备名称"
    )

    model_config = ConfigDict(
        str_strip_whitespace=True
    )


class DeviceResponse(BaseModel):
    id: int
    device_code: str
    device_name: str

    model_config = ConfigDict(
        from_attributes=True
    )

class DeviceListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[DeviceResponse]