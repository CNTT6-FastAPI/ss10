from sqlalchemy.orm import Session
from model import StudentRequestDTO, StudentModel
from fastapi import HTTPException

def create_students(db: Session, student: StudentRequestDTO):
    try:
        new_student = StudentModel(
            id = student.id,
            full_name = student.full_name,
            email = student.email
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return {
            "status_code": 201,
            "message": "Thêm thành công"
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Không thể thêm dữ liệu {str(e)}")
    
def get_all(db: Session):
    return db.query(StudentModel).all()