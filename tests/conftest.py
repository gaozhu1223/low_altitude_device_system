import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db, settings
from app.main import app
from app.models.device import Device


# 创建独立的测试数据库引擎
@pytest.fixture(scope="session")
def test_engine():
    test_database_url = URL.create(
        drivername="mysql+pymysql",
        username=settings.DB_USER,
        password=settings.DB_PASSWORD,
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database="low_altitude_test_db",
    )

    engine = create_engine(test_database_url, echo=False)

    # 根据 ORM 模型创建测试表
    Base.metadata.create_all(bind=engine)

    yield engine

    # 整个测试结束后删除测试表
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


# 每个测试用例使用独立的数据库会话
@pytest.fixture
def db_session(test_engine):
    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    with TestingSessionLocal() as db:
        # 测试前清理旧数据
        db.query(Device).delete()
        db.commit()

        yield db

        # 测试后清理本次数据
        db.query(Device).delete()
        db.commit()


# 创建 FastAPI 测试客户端，并替换数据库依赖
@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_db, None)