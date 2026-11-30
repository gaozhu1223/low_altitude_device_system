# 低空设备管理系统（Low Altitude Device Management System）

## 1. 项目简介

本项目是一个基于 Python FastAPI 和 MySQL 开发的低空设备管理系统后端项目，主要用于低空设备基础信息的管理。

通过 RESTful API 实现设备信息的新增、查询、修改和删除，并使用 SQLAlchemy 实现数据库操作，使用 Pydantic 进行请求数据校验。

## 2. 技术栈

| 技术 | 用途 |
|---|---|
| Python 3.12 | 后端开发语言 |
| FastAPI | Web API 框架 |
| MySQL 8.0 | 关系型数据库 |
| SQLAlchemy | ORM 数据库操作 |
| Pydantic | 请求参数校验 |
| Pytest | 自动化测试 |
| HTTPX | API 测试客户端 |
| Git / GitHub | 版本管理 |

## 3. 项目功能

目前已实现以下功能：

- 设备信息新增
- 设备列表查询
- 根据设备 ID 查询
- 设备信息修改
- 设备信息删除
- 设备编号唯一性校验
- 请求参数合法性校验
- 设备不存在时返回 404
- 重复设备编号时返回错误信息
- 基于独立测试数据库的自动化测试

## 4. 项目结构

```text
low_altitude_device_system/
├── app/
│   ├── core/
│   │   └── database.py       # 数据库连接与会话管理
│   ├── models/
│   │   └── device.py         # SQLAlchemy 数据模型
│   ├── routers/
│   │   └── device.py         # 设备管理 API 路由
│   ├── schemas/
│   │   └── device.py         # Pydantic 数据模型
│   └── main.py               # FastAPI 应用入口
├── tests/
│   ├── conftest.py           # 测试环境与数据库配置
│   └── test_device.py        # 设备 API 自动化测试
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. 环境要求

- Python 3.12
- MySQL 8.0
- pip
- Git

## 6. 项目运行

### 6.1 克隆项目

```bash
git clone https://github.com/gaozhu1223/low_altitude_device_system.git
cd low_altitude_device_system
```

### 6.2 创建虚拟环境

Windows PowerShell：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 6.3 安装依赖

```powershell
pip install -r requirements.txt
```

### 6.4 配置数据库

首先在 MySQL 中创建数据库：

```sql
CREATE DATABASE low_altitude_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

创建数据库用户并授权后，在项目根目录创建 `.env` 文件：

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=你的数据库用户名
DB_PASSWORD=你的数据库密码
DB_NAME=low_altitude_db
```

注意：请根据自己的 MySQL 配置填写信息，不要将 `.env` 上传到 GitHub。

当前项目使用 SQLAlchemy 模型映射已有的 `devices` 表。新环境部署时，需要先创建对应的数据表。

### 6.5 启动项目

```powershell
uvicorn app.main:app --reload
```

启动成功后访问：

- 服务地址：http://127.0.0.1:8000
- Swagger API 文档：http://127.0.0.1:8000/docs
- ReDoc API 文档：http://127.0.0.1:8000/redoc

## 7. API 接口

接口统一前缀：`/devices`

| 请求方法 | 接口地址 | 功能 |
|---|---|---|
| GET | `/devices/` | 获取设备列表 |
| POST | `/devices/` | 新增设备 |
| GET | `/devices/{device_id}` | 获取指定设备 |
| PUT | `/devices/{device_id}` | 修改设备 |
| DELETE | `/devices/{device_id}` | 删除设备 |

### 新增设备示例

请求方式：`POST`

请求地址：`/devices/`

请求 JSON：

```json
{
  "device_code": "UAV-0001",
  "device_name": "巡检无人机A01"
}
```

## 8. 自动化测试

项目使用 Pytest 和 FastAPI TestClient 进行接口测试。

测试数据库使用独立的 `low_altitude_test_db`，与正式数据库隔离。

运行全部测试：

```powershell
pytest -v
```

当前已完成 11 项自动化测试，覆盖设备新增、查询、修改、删除、重复编号及非法参数等场景。

## 9. 后续计划

- 增加设备类型和设备状态管理
- 增加设备列表分页查询
- 增加设备创建时间和更新时间
- 引入 Alembic 数据库迁移工具
- 增加统一异常处理
- 使用 Docker Compose 部署 FastAPI 和 MySQL
- 完善系统日志和接口测试
