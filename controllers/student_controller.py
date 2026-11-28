from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models.models import Student, Course, Enrollment, Message, Transfer, LoginRecord
from utils.helpers import calculate_gpa, recommend_friends, check_transfer_risk, get_student_statistics

class StudentController:
    def __init__(self, db: Session):
        self.db = db
    
    def register_student(self, student_id: str, name: str, birth_date: datetime,
                        id_card: str, address: str) -> Student:
        """注册新学生"""
        student = Student(
            student_id=student_id,
            name=name,
            birth_date=birth_date,
            id_card=id_card,
            address=address
        )
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student
    
    def get_student_by_id(self, student_id: str) -> Student:
        """根据学号查找学生"""
        return self.db.query(Student).filter(Student.student_id == student_id).first()
    
    def enroll_course(self, student_id: int, course_id: int) -> Enrollment:
        """学生选课"""
        enrollment = Enrollment(
            student_id=student_id,
            course_id=course_id
        )
        self.db.add(enrollment)
        self.db.commit()
        self.db.refresh(enrollment)
        return enrollment
    
    def record_grade(self, enrollment_id: int, grade: float) -> Enrollment:
        """记录课程成绩"""
        enrollment = self.db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
        if enrollment:
            enrollment.grade = grade
            self.db.commit()
            self.db.refresh(enrollment)
        return enrollment
    
    def add_friend(self, student_id1: str, student_id2: str) -> dict:
        """添加好友（使用学号）"""
        student1 = self.get_student_by_id(student_id1)
        student2 = self.get_student_by_id(student_id2)
        
        if not student1:
            # 尝试将字符串ID转换为整数ID
            try:
                student1_obj = self.db.query(Student).filter(Student.id == int(student_id1)).first()
                if student1_obj:
                    student1 = student1_obj
            except (ValueError, TypeError):
                pass
                
        if not student2:
            # 尝试将字符串ID转换为整数ID
            try:
                student2_obj = self.db.query(Student).filter(Student.id == int(student_id2)).first()
                if student2_obj:
                    student2 = student2_obj
            except (ValueError, TypeError):
                pass
        
        if not student1:
            return {"success": False, "message": "发送者学号不存在"}
        
        if not student2:
            return {"success": False, "message": "接收者学号不存在"}
        
        # 检查是否已经是好友
        if student2 in student1.friends:
            return {"success": False, "message": "已经是好友关系"}
                
        # 双向添加好友
        student1.friends.append(student2)
        student2.friends.append(student1)
        self.db.commit()
        return {"success": True, "message": "添加好友成功"}
    
    def send_message(self, sender_id: str, receiver_id: str, content: str) -> dict:
        """发送消息（使用学号）"""
        sender = self.get_student_by_id(sender_id)
        receiver = self.get_student_by_id(receiver_id)
        
        if not sender:
            # 尝试将字符串ID转换为整数ID
            try:
                sender_obj = self.db.query(Student).filter(Student.id == int(sender_id)).first()
                if sender_obj:
                    sender = sender_obj
            except (ValueError, TypeError):
                pass
                
        if not receiver:
            # 尝试将字符串ID转换为整数ID
            try:
                receiver_obj = self.db.query(Student).filter(Student.id == int(receiver_id)).first()
                if receiver_obj:
                    receiver = receiver_obj
            except (ValueError, TypeError):
                pass
                
        if not sender:
            return {"success": False, "message": "发送者学号不存在"}
            
        if not receiver:
            return {"success": False, "message": "接收者学号不存在"}
            
        # 检查是否是好友
        if receiver not in sender.friends:
            return {"success": False, "message": "只能给好友发送消息"}
            
        message = Message(
            sender_id=sender.id,
            receiver_id=receiver.id,
            content=content
        )
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return {"success": True, "message": "消息发送成功", "data": message}
    
    def transfer_money(self, sender_id: str, receiver_id: str, amount: float) -> dict:
        """转账（使用学号）"""
        sender = self.get_student_by_id(sender_id)
        receiver = self.get_student_by_id(receiver_id)
        
        if not sender:
            # 尝试将字符串ID转换为整数ID
            try:
                sender_obj = self.db.query(Student).filter(Student.id == int(sender_id)).first()
                if sender_obj:
                    sender = sender_obj
            except (ValueError, TypeError):
                pass
                
        if not receiver:
            # 尝试将字符串ID转换为整数ID
            try:
                receiver_obj = self.db.query(Student).filter(Student.id == int(receiver_id)).first()
                if receiver_obj:
                    receiver = receiver_obj
            except (ValueError, TypeError):
                pass
        
        if not sender:
            return {"success": False, "message": "发送者学号不存在"}
        
        if not receiver:
            return {"success": False, "message": "接收者学号不存在"}
        
        # 检查转账风险
        risk_check = check_transfer_risk(sender, amount)
        if risk_check["is_risky"]:
            return {"success": False, "message": f"转账风险: {risk_check['reason']}"}
        
        # 执行转账
        sender.balance -= amount
        receiver.balance += amount
        
        transfer = Transfer(
            sender_id=sender.id,
            receiver_id=receiver.id,
            amount=amount
        )
        
        self.db.add(transfer)
        self.db.commit()
        self.db.refresh(transfer)
        return {"success": True, "message": "转账成功", "transfer": transfer}
    
    def record_login(self, student_id: int) -> LoginRecord:
        """记录登录"""
        login_record = LoginRecord(student_id=student_id)
        self.db.add(login_record)
        self.db.commit()
        self.db.refresh(login_record)
        return login_record
    
    def get_student_info(self, student_id: int) -> dict:
        """获取学生信息"""
        student = self.db.query(Student).filter(Student.id == student_id).first()
        if not student:
            return None
        
        return {
            "basic_info": {
                "student_id": student.student_id,
                "name": student.name,
                "birth_date": student.birth_date,
                "address": student.address,
                "balance": student.balance
            },
            "statistics": get_student_statistics(student),
            "recommended_friends": recommend_friends(student, self.db)
        }
        
    def get_friends(self, student_id: str) -> list:
        """获取学生的好友列表"""
        student = self.get_student_by_id(student_id)
        if not student:
            return []
            
        return [{
            "id": friend.id,
            "student_id": friend.student_id,
            "name": friend.name
        } for friend in student.friends]
        
    def get_messages(self, student_id: str, message_type=None, date_range=None) -> list:
        """获取学生的消息列表，支持过滤"""
        student = self.get_student_by_id(student_id)
        if not student:
            return []
            
        # 获取基础消息列表
        received_messages = [{
            "id": msg.id,
            "sender_id": msg.sender.student_id,
            "sender_name": msg.sender.name,
            "receiver_id": msg.receiver.student_id,
            "receiver_name": msg.receiver.name,
            "content": msg.content,
            "time": msg.send_time,
            "type": "received"
        } for msg in student.received_messages]
        
        sent_messages = [{
            "id": msg.id,
            "sender_id": msg.sender.student_id,
            "sender_name": msg.sender.name,
            "receiver_id": msg.receiver.student_id,
            "receiver_name": msg.receiver.name,
            "content": msg.content,
            "time": msg.send_time,
            "type": "sent"
        } for msg in student.sent_messages]
        
        # 根据消息类型过滤
        if message_type == "已发送":
            all_messages = sent_messages
        elif message_type == "已接收":
            all_messages = received_messages
        else:
            all_messages = received_messages + sent_messages
        
        # 根据日期范围过滤
        if date_range:
            now = datetime.now()
            if date_range == "今天":
                today = now.replace(hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= today]
            elif date_range == "本周":
                start_of_week = now - timedelta(days=now.weekday())
                start_of_week = start_of_week.replace(hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= start_of_week]
            elif date_range == "本月":
                start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= start_of_month]
        
        # 按时间排序
        all_messages.sort(key=lambda x: x["time"], reverse=True)
        
        return all_messages
        
    def get_all_messages(self, student_id=None, message_type=None, date_range=None) -> list:
        """获取所有消息记录（管理员用）"""
        # 如果指定了学生ID，则只查询该学生的消息
        if student_id:
            return self.get_messages(student_id, message_type, date_range)
        
        # 查询所有消息
        messages = self.db.query(Message).all()
        
        # 转换为字典列表
        all_messages = []
        for msg in messages:
            message_info = {
                "id": msg.id,
                "sender_id": msg.sender.student_id,
                "sender_name": msg.sender.name,
                "receiver_id": msg.receiver.student_id,
                "receiver_name": msg.receiver.name,
                "content": msg.content,
                "time": msg.send_time,
                "type": "system"  # 对管理员来说，所有消息都是系统消息
            }
            all_messages.append(message_info)
        
        # 根据日期范围过滤
        if date_range:
            now = datetime.now()
            if date_range == "今天":
                today = now.replace(hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= today]
            elif date_range == "本周":
                start_of_week = now - timedelta(days=now.weekday())
                start_of_week = start_of_week.replace(hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= start_of_week]
            elif date_range == "本月":
                start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                all_messages = [msg for msg in all_messages if msg["time"] >= start_of_month]
        
        # 按时间排序
        all_messages.sort(key=lambda x: x["time"], reverse=True)
        
        return all_messages
        
    def get_transfers(self, student_id: str, transfer_type=None, min_amount=None, max_amount=None, date_range=None) -> list:
        """获取学生的转账记录，支持过滤"""
        student = self.get_student_by_id(student_id)
        if not student:
            return []
            
        # 获取基础转账列表
        received_transfers = [{
            "id": t.id,
            "sender_id": t.sender.student_id,
            "sender_name": t.sender.name,
            "receiver_id": t.receiver.student_id,
            "receiver_name": t.receiver.name,
            "amount": t.amount,
            "time": t.transfer_time,
            "type": "received"
        } for t in student.received_transfers]
        
        sent_transfers = [{
            "id": t.id,
            "sender_id": t.sender.student_id,
            "sender_name": t.sender.name,
            "receiver_id": t.receiver.student_id,
            "receiver_name": t.receiver.name,
            "amount": t.amount,
            "time": t.transfer_time,
            "type": "sent"
        } for t in student.sent_transfers]
        
        # 根据转账类型过滤
        if transfer_type == "已转出":
            all_transfers = sent_transfers
        elif transfer_type == "已收到":
            all_transfers = received_transfers
        else:
            all_transfers = received_transfers + sent_transfers
        
        # 根据金额范围过滤
        if min_amount is not None:
            all_transfers = [t for t in all_transfers if t["amount"] >= min_amount]
        if max_amount is not None:
            all_transfers = [t for t in all_transfers if t["amount"] <= max_amount]
        
        # 根据日期范围过滤
        if date_range:
            now = datetime.now()
            if date_range == "今天":
                today = now.replace(hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= today]
            elif date_range == "本周":
                start_of_week = now - timedelta(days=now.weekday())
                start_of_week = start_of_week.replace(hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= start_of_week]
            elif date_range == "本月":
                start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= start_of_month]
        
        # 按时间排序
        all_transfers.sort(key=lambda x: x["time"], reverse=True)
        
        return all_transfers
        
    def get_all_transfers(self, student_id=None, transfer_type=None, min_amount=None, max_amount=None, date_range=None) -> list:
        """获取所有转账记录（管理员用）"""
        # 如果指定了学生ID，则只查询该学生的转账
        if student_id:
            return self.get_transfers(student_id, transfer_type, min_amount, max_amount, date_range)
        
        # 查询所有转账
        transfers = self.db.query(Transfer).all()
        
        # 转换为字典列表
        all_transfers = []
        for t in transfers:
            transfer_info = {
                "id": t.id,
                "sender_id": t.sender.student_id,
                "sender_name": t.sender.name,
                "receiver_id": t.receiver.student_id,
                "receiver_name": t.receiver.name,
                "amount": t.amount,
                "time": t.transfer_time,
                "type": "system"  # 对管理员来说，所有转账都是系统记录
            }
            all_transfers.append(transfer_info)
        
        # 根据金额范围过滤
        if min_amount is not None:
            all_transfers = [t for t in all_transfers if t["amount"] >= min_amount]
        if max_amount is not None:
            all_transfers = [t for t in all_transfers if t["amount"] <= max_amount]
        
        # 根据日期范围过滤
        if date_range:
            now = datetime.now()
            if date_range == "今天":
                today = now.replace(hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= today]
            elif date_range == "本周":
                start_of_week = now - timedelta(days=now.weekday())
                start_of_week = start_of_week.replace(hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= start_of_week]
            elif date_range == "本月":
                start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                all_transfers = [t for t in all_transfers if t["time"] >= start_of_month]
        
        # 按时间排序
        all_transfers.sort(key=lambda x: x["time"], reverse=True)
        
        return all_transfers