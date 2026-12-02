from logging.config import fileConfig

from alembic import context

from app.core.database import Base, DATABASE_URL, engine
from app.models.device import Device  # 确保设备模型被加载


# 获取 Alembic 配置对象
config = context.config

# 配置日志
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 告诉 Alembic：数据库模型的元数据在哪里
target_metadata = Base.metadata


def run_migrations_offline():
    """离线模式：不建立数据库连接，生成 SQL。"""

    url = DATABASE_URL.render_as_string(hide_password=False)

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """在线模式：连接数据库，执行迁移。"""

    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()