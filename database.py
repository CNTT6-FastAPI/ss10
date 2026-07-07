# File này chỉ dùng để cấu hình kết nối database
# Dùng thư viện sqlalchemy giúp kết nối với mysql
# Tải thu viện về - pip3 install sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Bước 1: Cấu hình connection tới Database
DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/school_db"

# Bước 2: Cấu hình Bộ điều phối kết nối vật lý (Connection Pool)
engine = create_engine(DATABASE_URL)

# Bước 3: Tạo ra localsession để gửi dữ liệu
LocalSession = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind = engine
)

Base = declarative_base()

# Bước 4: Tạo hàm để gọi dữ liệu khởi chạy
def get_db():
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()
