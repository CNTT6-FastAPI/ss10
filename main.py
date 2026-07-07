from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from sqlalchemy import text
from model import StudentModel, StudentRequestDTO
from student_services import create_students, get_all

app = FastAPI(
    title="Demo Connection Database"
)
# Dùng để khai báo yêu cầu python gửi yêu cầu tới dtb và tạo bảng
Base.metadata.create_all(bind = engine)

@app.get("/test-connections")
def test_connections(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Lỗi không kết nối được {str(e)}")

@app.post("/students", tags=["Students"])
def add_students(student: StudentRequestDTO, db: Session = Depends(get_db)):
    result = create_students(db, student)
    return result

@app.get("/students", tags=["Students"])
def get_all_students(db: Session = Depends(get_db)):
    result = get_all(db)

    return result