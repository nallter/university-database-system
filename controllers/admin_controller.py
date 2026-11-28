from sqlalchemy.orm import Session
from models.models import Course, Department, Student, Enrollment

class AdminController:
    def __init__(self, db: Session):
        self.db = db
    
    def add_department(self, dept_id: str, name: str) -> Department:
        """添加院系"""
        department = Department(
            dept_id=dept_id,
            name=name
        )
        self.db.add(department)
        self.db.commit()
        self.db.refresh(department)
        return department
    
    def add_course(self, course_id: str, name: str, department_id: int, credits: float) -> Course:
        """添加课程"""
        course = Course(
            course_id=course_id,
            name=name,
            department_id=department_id,
            credits=credits
        )
        self.db.add(course)
        self.db.commit()
        self.db.refresh(course)
        return course
    
    def update_course(self, course_id: int, name: str = None, 
                     department_id: int = None, credits: float = None) -> Course:
        """更新课程信息"""
        course = self.db.query(Course).filter(Course.id == course_id).first()
        if course:
            if name:
                course.name = name
            if department_id:
                course.department_id = department_id
            if credits:
                course.credits = credits
            self.db.commit()
            self.db.refresh(course)
        return course
    
    def delete_course(self, course_id: int) -> bool:
        """删除课程"""
        course = self.db.query(Course).filter(Course.id == course_id).first()
        if course:
            self.db.delete(course)
            self.db.commit()
            return True
        return False
    
    def get_course_statistics(self, course_id: int) -> dict:
        """获取课程统计信息"""
        course = self.db.query(Course).filter(Course.id == course_id).first()
        if not course:
            return None
        
        enrollments = self.db.query(Enrollment).filter(Enrollment.course_id == course_id).all()
        total_students = len(enrollments)
        grades = [e.grade for e in enrollments if e.grade is not None]
        
        return {
            "course_info": {
                "course_id": course.course_id,
                "name": course.name,
                "department": course.department.name,
                "credits": course.credits
            },
            "statistics": {
                "total_students": total_students,
                "average_grade": sum(grades) / len(grades) if grades else None,
                "pass_rate": len([g for g in grades if g >= 60]) / len(grades) if grades else None
            }
        }
    
    def get_department_statistics(self, department_id: int) -> dict:
        """获取院系统计信息"""
        department = self.db.query(Department).filter(Department.id == department_id).first()
        if not department:
            return None
        
        courses = self.db.query(Course).filter(Course.department_id == department_id).all()
        total_courses = len(courses)
        total_students = sum(len(course.enrollments) for course in courses)
        
        return {
            "department_info": {
                "dept_id": department.dept_id,
                "name": department.name
            },
            "statistics": {
                "total_courses": total_courses,
                "total_students": total_students,
                "average_students_per_course": total_students / total_courses if total_courses > 0 else 0
            }
        }