from datetime import datetime
from typing import List, Dict
from sqlalchemy.orm import Session
from models.models import Student, Course, Department, Enrollment, Message, Transfer

def calculate_gpa(student: Student) -> float:
    """计算学生的GPA"""
    if not student.enrollments:
        return 0.0
    
    total_credits = 0
    weighted_sum = 0
    
    for enrollment in student.enrollments:
        if enrollment.grade is not None:
            total_credits += enrollment.course.credits
            weighted_sum += enrollment.grade * enrollment.course.credits
    
    return weighted_sum / total_credits if total_credits > 0 else 0.0

def recommend_friends(student: Student, db: Session, limit: int = 5) -> List[Student]:
    """推荐好友"""
    # 获取学生所在院系
    student_departments = set()
    for enrollment in student.enrollments:
        student_departments.add(enrollment.course.department_id)
    
    # 查找同院系的学生
    potential_friends = db.query(Student).join(Enrollment).join(Course).filter(
        Course.department_id.in_(student_departments),
        Student.id != student.id
    ).distinct().all()
    
    # 排除已经是好友的学生
    current_friends = set(friend.id for friend in student.friends)
    potential_friends = [f for f in potential_friends if f.id not in current_friends]
    
    # 按共同课程数量排序
    potential_friends.sort(
        key=lambda x: len(set(e.course_id for e in x.enrollments) & 
                        set(e.course_id for e in student.enrollments)),
        reverse=True
    )
    
    return potential_friends[:limit]

def check_transfer_risk(student: Student, amount: float) -> Dict[str, bool]:
    """检查转账风险"""
    # 检查余额是否足够
    if student.balance < amount:
        return {"is_risky": True, "reason": "余额不足"}
    
    # 检查是否是大额转账（超过1000元）
    if amount > 1000:
        return {"is_risky": True, "reason": "大额转账"}
    
    # 检查24小时内的转账次数
    recent_transfers = [t for t in student.sent_transfers 
                       if (datetime.now() - t.transfer_time).total_seconds() < 86400]
    if len(recent_transfers) >= 5:
        return {"is_risky": True, "reason": "24小时内转账次数过多"}
    
    return {"is_risky": False, "reason": None}

def get_student_statistics(student: Student) -> Dict:
    """获取学生统计信息"""
    return {
        "total_courses": len(student.enrollments),
        "completed_courses": len([e for e in student.enrollments if e.grade is not None]),
        "gpa": calculate_gpa(student),
        "total_friends": len(student.friends),
        "total_transfers": len(student.sent_transfers) + len(student.received_transfers),
        "total_messages": len(student.sent_messages) + len(student.received_messages)
    }