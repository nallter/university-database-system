from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Friendship(Base):
    __tablename__ = 'friendship'
    
    student_id1 = Column(Integer, primary_key=True)
    student_id2 = Column(Integer, primary_key=True)  
    friendship_date = Column(DateTime, default=datetime.now)

# 好友关系辅助表（用于多对多关系）
friendship_table = Table('friendship', Base.metadata,
    Column('student_id1', Integer, primary_key=True),
    Column('student_id2', Integer, primary_key=True),
    Column('friendship_date', DateTime, default=datetime.now),
    extend_existing=True
)

class Student(Base):
    __tablename__ = 'student'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(String(20), unique=True, nullable=False)  # 学号
    name = Column(String(50), nullable=False)  # 姓名
    birth_date = Column(DateTime, nullable=False)  # 出生日期
    id_card = Column(String(18), unique=True, nullable=False)  # 身份证号
    address = Column(String(200))  # 地址
    balance = Column(Float, default=0.0)  # 账户余额
    
    # 关系
    enrollments = relationship("Enrollment", back_populates="student")
    login_records = relationship("LoginRecord", back_populates="student")
    sent_messages = relationship("Message", foreign_keys="Message.sender_id", back_populates="sender")
    received_messages = relationship("Message", foreign_keys="Message.receiver_id", back_populates="receiver")
    sent_transfers = relationship("Transfer", foreign_keys="Transfer.sender_id", back_populates="sender")
    received_transfers = relationship("Transfer", foreign_keys="Transfer.receiver_id", back_populates="receiver")
    
    # 好友关系 - 使用ID关联
    friends = relationship(
        "Student",
        secondary=friendship_table,
        primaryjoin=id==friendship_table.c.student_id1,
        secondaryjoin=id==friendship_table.c.student_id2,
        backref="friend_of"
    )

class Department(Base):
    __tablename__ = 'department'
    
    id = Column(Integer, primary_key=True)
    dept_id = Column(String(20), unique=True, nullable=False)  # 院系编号
    name = Column(String(100), nullable=False)  # 院系名称
    
    # 关系
    courses = relationship("Course", back_populates="department")

class Course(Base):
    __tablename__ = 'course'
    
    id = Column(Integer, primary_key=True)
    course_id = Column(String(20), unique=True, nullable=False)  # 课程号
    name = Column(String(100), nullable=False)  # 课程名称
    department_id = Column(Integer, ForeignKey('department.id'))  # 开课院系
    credits = Column(Float, nullable=False)  # 学分
    
    # 关系
    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="course")

class Enrollment(Base):
    __tablename__ = 'enrollment'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'))
    course_id = Column(Integer, ForeignKey('course.id'))
    grade = Column(Float)  # 成绩
    enrollment_date = Column(DateTime, default=datetime.now)
    
    # 关系
    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")

class LoginRecord(Base):
    __tablename__ = 'login_record'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student.id'))
    login_time = Column(DateTime, default=datetime.now)
    
    # 关系
    student = relationship("Student", back_populates="login_records")

class Message(Base):
    __tablename__ = 'message'
    
    id = Column(Integer, primary_key=True)
    sender_id = Column(Integer, ForeignKey('student.id'))
    receiver_id = Column(Integer, ForeignKey('student.id'))
    content = Column(String(1000))
    send_time = Column(DateTime, default=datetime.now)
    
    # 关系
    sender = relationship("Student", foreign_keys=[sender_id], back_populates="sent_messages")
    receiver = relationship("Student", foreign_keys=[receiver_id], back_populates="received_messages")

class Transfer(Base):
    __tablename__ = 'transfer'
    
    id = Column(Integer, primary_key=True)
    sender_id = Column(Integer, ForeignKey('student.id'))
    receiver_id = Column(Integer, ForeignKey('student.id'))
    amount = Column(Float, nullable=False)
    transfer_time = Column(DateTime, default=datetime.now)
    
    # 关系
    sender = relationship("Student", foreign_keys=[sender_id], back_populates="sent_transfers")
    receiver = relationship("Student", foreign_keys=[receiver_id], back_populates="received_transfers")