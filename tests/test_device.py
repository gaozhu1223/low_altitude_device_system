# 测试新增设备
def test_create_device(client):
    response = client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-001",
            "device_name": "自动化测试无人机",
        },
    )

    assert response.status_code == 201

    data = response.json()
    assert data["device_code"] == "UAV-TEST-001"
    assert data["device_name"] == "自动化测试无人机"
    assert "id" in data


# 测试查询所有设备
def test_get_devices(client):
    client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-002",
            "device_name": "测试设备02",
        },
    )

    response = client.get("/devices/")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 1
    assert data["page"] == 1
    assert data["page_size"] == 10
    assert len(data["items"]) == 1
    assert data["items"][0]["device_code"] == "UAV-TEST-002"


# 测试根据 ID 查询设备
def test_get_device(client):
    create_response = client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-003",
            "device_name": "测试设备03",
        },
    )

    device_id = create_response.json()["id"]

    response = client.get(f"/devices/{device_id}")

    assert response.status_code == 200
    assert response.json()["device_code"] == "UAV-TEST-003"


# 测试查询不存在的设备
def test_get_device_not_found(client):
    response = client.get("/devices/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "设备不存在"


# 测试修改设备
def test_update_device(client):
    create_response = client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-004",
            "device_name": "修改前的设备名称",
        },
    )

    device_id = create_response.json()["id"]

    response = client.put(
        f"/devices/{device_id}",
        json={
            "device_code": "UAV-TEST-004",
            "device_name": "修改后的设备名称",
        },
    )

    assert response.status_code == 200
    assert response.json()["device_name"] == "修改后的设备名称"


# 测试删除设备
def test_delete_device(client):
    create_response = client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-005",
            "device_name": "待删除设备",
        },
    )

    device_id = create_response.json()["id"]

    response = client.delete(f"/devices/{device_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "设备删除成功"

    # 再次查询，确认设备已经不存在
    get_response = client.get(f"/devices/{device_id}")
    assert get_response.status_code == 404


# 测试重复设备编号
def test_create_duplicate_device(client):
    payload = {
        "device_code": "UAV-TEST-006",
        "device_name": "重复编号测试设备",
    }

    first_response = client.post("/devices/", json=payload)
    second_response = client.post("/devices/", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "设备编号已经存在"

    # 测试修改不存在的设备
def test_update_device_not_found(client):
    response = client.put(
        "/devices/999999",
        json={
            "device_code": "UAV-TEST-007",
            "device_name": "不存在的设备",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "设备不存在"


# 测试删除不存在的设备
def test_delete_device_not_found(client):
    response = client.delete("/devices/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "设备不存在"


# 测试修改时使用其他设备已占用的编号
def test_update_duplicate_device_code(client):
    client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-008",
            "device_name": "设备A",
        },
    )

    second_response = client.post(
        "/devices/",
        json={
            "device_code": "UAV-TEST-009",
            "device_name": "设备B",
        },
    )

    device_id = second_response.json()["id"]

    response = client.put(
        f"/devices/{device_id}",
        json={
            "device_code": "UAV-TEST-008",
            "device_name": "修改后的设备B",
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "设备编号已经被其他设备使用"


# 测试提交不合法的设备数据
def test_create_device_invalid_data(client):
    response = client.post(
        "/devices/",
        json={
            "device_code": "",
            "device_name": "测试设备",
        },
    )

    assert response.status_code == 422


def test_get_devices_pagination(client):
    # 创建 15 台测试设备
    for i in range(15):
        response = client.post(
            "/devices/",
            json={
                "device_code": f"PAGE-{i:03d}",
                "device_name": f"分页测试设备{i}"
            }
        )
        assert response.status_code == 201

    # 查询第一页
    response = client.get("/devices/?page=1&page_size=10")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 15
    assert data["page"] == 1
    assert data["page_size"] == 10
    assert len(data["items"]) == 10

    # 查询第二页
    response = client.get("/devices/?page=2&page_size=10")

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 15
    assert data["page"] == 2
    assert len(data["items"]) == 5


def test_get_devices_pagination_default(client):
    response = client.get("/devices/")

    assert response.status_code == 200

    data = response.json()

    assert data["page"] == 1
    assert data["page_size"] == 10
    assert isinstance(data["items"], list)


def test_get_devices_pagination_invalid(client):
    # 页码不能小于 1
    response = client.get("/devices/?page=0")
    assert response.status_code == 422

    # 每页数量不能大于 100
    response = client.get("/devices/?page_size=101")
    assert response.status_code == 422
