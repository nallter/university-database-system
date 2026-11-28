-- =============================================
-- 大学生选课管理系统 - 数据库架构
-- =============================================

-- 删除已存在的表 (按依赖关系倒序删除)
DROP TABLE IF EXISTS LoginRecord;
DROP TABLE IF EXISTS Transfer;
DROP TABLE IF EXISTS Message;
DROP TABLE IF EXISTS Friendship;
DROP TABLE IF EXISTS Enrollment;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Department;
DROP TABLE IF EXISTS Student;

-- =============================================
-- 1. 学生表 (Student)
-- =============================================
CREATE TABLE Student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id VARCHAR(20) NOT NULL UNIQUE,    -- 学号 (候选键)
    name VARCHAR(50) NOT NULL,                 -- 姓名
    birth_date DATE,                           -- 出生日期
    id_card VARCHAR(18) UNIQUE,                -- 身份证号 (候选键)
    address TEXT,                              -- 地址
    balance DECIMAL(10,2) DEFAULT 0.00         -- 账户余额
);

-- 为学生表创建索引
CREATE INDEX idx_student_student_id ON Student(student_id);
CREATE INDEX idx_student_id_card ON Student(id_card);
CREATE INDEX idx_student_name ON Student(name);

-- =============================================
-- 2. 院系表 (Department)
-- =============================================
CREATE TABLE Department (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dept_id VARCHAR(10) NOT NULL UNIQUE,       -- 院系编号 (候选键)
    name VARCHAR(100) NOT NULL                 -- 院系名称
);

-- 为院系表创建索引
CREATE INDEX idx_department_dept_id ON Department(dept_id);

-- =============================================
-- 3. 课程表 (Course)
-- =============================================
CREATE TABLE Course (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id VARCHAR(10) NOT NULL UNIQUE,     -- 课程号 (候选键)
    name VARCHAR(100) NOT NULL,                -- 课程名称
    department_id INTEGER NOT NULL,            -- 所属院系 (外键)
    credits INTEGER NOT NULL CHECK(credits > 0), -- 学分
    
    -- 外键约束
    FOREIGN KEY (department_id) REFERENCES Department(id) 
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- 为课程表创建索引
CREATE INDEX idx_course_course_id ON Course(course_id);
CREATE INDEX idx_course_department_id ON Course(department_id);

-- =============================================
-- 4. 选课表 (Enrollment) - M:N关系转换
-- =============================================
CREATE TABLE Enrollment (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,               -- 学生ID (外键)
    course_id INTEGER NOT NULL,                -- 课程ID (外键)
    grade DECIMAL(5,2) CHECK(grade >= 0 AND grade <= 100), -- 成绩
    enrollment_date DATE DEFAULT CURRENT_DATE, -- 选课日期
    
    -- 外键约束
    FOREIGN KEY (student_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (course_id) REFERENCES Course(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    -- 唯一性约束 (学生不能重复选同一门课)
    UNIQUE(student_id, course_id)
);

-- 为选课表创建索引
CREATE INDEX idx_enrollment_student_id ON Enrollment(student_id);
CREATE INDEX idx_enrollment_course_id ON Enrollment(course_id);
CREATE INDEX idx_enrollment_composite ON Enrollment(student_id, course_id);

-- =============================================
-- 5. 好友关系表 (Friendship) - M:N自关联转换
-- =============================================
CREATE TABLE Friendship (
    student_id1 INTEGER NOT NULL,              -- 学生1 (复合主键, 外键)
    student_id2 INTEGER NOT NULL,              -- 学生2 (复合主键, 外键)
    friendship_date DATE DEFAULT CURRENT_DATE, -- 建立时间
    
    -- 复合主键
    PRIMARY KEY (student_id1, student_id2),
    
    -- 外键约束
    FOREIGN KEY (student_id1) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (student_id2) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    -- 检查约束 (不能和自己成为好友)
    CHECK(student_id1 != student_id2),
    -- 确保好友关系的有序性 (避免重复记录)
    CHECK(student_id1 < student_id2)
);

-- 为好友关系表创建索引
CREATE INDEX idx_friendship_student_id1 ON Friendship(student_id1);
CREATE INDEX idx_friendship_student_id2 ON Friendship(student_id2);

-- =============================================
-- 6. 消息表 (Message)
-- =============================================
CREATE TABLE Message (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_id INTEGER NOT NULL,                -- 发送者ID (外键)
    receiver_id INTEGER NOT NULL,              -- 接收者ID (外键)
    content TEXT NOT NULL,                     -- 消息内容
    send_time DATETIME DEFAULT CURRENT_TIMESTAMP, -- 发送时间
    
    -- 外键约束
    FOREIGN KEY (sender_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    -- 检查约束 (不能给自己发消息)
    CHECK(sender_id != receiver_id)
);

-- 为消息表创建索引
CREATE INDEX idx_message_sender_id ON Message(sender_id);
CREATE INDEX idx_message_receiver_id ON Message(receiver_id);
CREATE INDEX idx_message_send_time ON Message(send_time);

-- =============================================
-- 7. 转账表 (Transfer)
-- =============================================
CREATE TABLE Transfer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_id INTEGER NOT NULL,                -- 转出方ID (外键)
    receiver_id INTEGER NOT NULL,              -- 转入方ID (外键)
    amount DECIMAL(10,2) NOT NULL CHECK(amount > 0), -- 转账金额
    transfer_time DATETIME DEFAULT CURRENT_TIMESTAMP, -- 转账时间
    
    -- 外键约束
    FOREIGN KEY (sender_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    -- 检查约束 (不能给自己转账)
    CHECK(sender_id != receiver_id)
);

-- 为转账表创建索引
CREATE INDEX idx_transfer_sender_id ON Transfer(sender_id);
CREATE INDEX idx_transfer_receiver_id ON Transfer(receiver_id);
CREATE INDEX idx_transfer_transfer_time ON Transfer(transfer_time);

-- =============================================
-- 8. 登录记录表 (LoginRecord)
-- =============================================
CREATE TABLE LoginRecord (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,               -- 学生ID (外键)
    login_time DATETIME DEFAULT CURRENT_TIMESTAMP, -- 登录时间
    
    -- 外键约束
    FOREIGN KEY (student_id) REFERENCES Student(id) 
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- 为登录记录表创建索引
CREATE INDEX idx_loginrecord_student_id ON LoginRecord(student_id);
CREATE INDEX idx_loginrecord_login_time ON LoginRecord(login_time);

-- =============================================
-- 视图定义 (简化复杂查询)
-- =============================================

-- 1. 学生详细信息视图
CREATE VIEW StudentDetailView AS
SELECT 
    s.id,
    s.student_id,
    s.name,
    s.birth_date,
    s.id_card,
    s.address,
    s.balance,
    COUNT(DISTINCT f1.student_id2) + COUNT(DISTINCT f2.student_id1) AS friend_count,
    COUNT(DISTINCT e.course_id) AS course_count
FROM Student s
LEFT JOIN Friendship f1 ON s.id = f1.student_id1
LEFT JOIN Friendship f2 ON s.id = f2.student_id2
LEFT JOIN Enrollment e ON s.id = e.student_id
GROUP BY s.id, s.student_id, s.name, s.birth_date, s.id_card, s.address, s.balance;

-- 2. 课程详细信息视图
CREATE VIEW CourseDetailView AS
SELECT 
    c.id,
    c.course_id,
    c.name AS course_name,
    c.credits,
    d.name AS department_name,
    d.dept_id,
    COUNT(e.student_id) AS enrollment_count
FROM Course c
JOIN Department d ON c.department_id = d.id
LEFT JOIN Enrollment e ON c.id = e.course_id
GROUP BY c.id, c.course_id, c.name, c.credits, d.name, d.dept_id;

-- 3. 学生选课成绩视图
CREATE VIEW StudentGradeView AS
SELECT 
    s.student_id,
    s.name AS student_name,
    c.course_id,
    c.name AS course_name,
    c.credits,
    e.grade,
    e.enrollment_date,
    d.name AS department_name
FROM Student s
JOIN Enrollment e ON s.id = e.student_id
JOIN Course c ON e.course_id = c.id
JOIN Department d ON c.department_id = d.id;

-- =============================================
-- 触发器定义 (业务逻辑保障)
-- =============================================

-- 1. 转账触发器 (自动更新余额)
CREATE TRIGGER update_balance_on_transfer
AFTER INSERT ON Transfer
FOR EACH ROW
BEGIN
    -- 扣除转出方余额
    UPDATE Student 
    SET balance = balance - NEW.amount 
    WHERE id = NEW.sender_id;
    
    -- 增加转入方余额
    UPDATE Student 
    SET balance = balance + NEW.amount 
    WHERE id = NEW.receiver_id;
END;

-- 2. 好友关系对称性触发器
CREATE TRIGGER ensure_friendship_symmetry
AFTER INSERT ON Friendship
FOR EACH ROW
BEGIN
    -- 确保好友关系是双向的
    INSERT OR IGNORE INTO Friendship (student_id1, student_id2, friendship_date)
    VALUES (NEW.student_id2, NEW.student_id1, NEW.friendship_date);
END;

-- =============================================
-- 示例数据插入
-- =============================================

-- 插入院系数据
-- Original sample rows omitted.

-- 插入课程数据
-- Original sample rows omitted.

-- =============================================
-- 查询示例
-- =============================================

-- 1. 查询所有学生的详细信息
-- SELECT * FROM StudentDetailView;

-- 2. 查询某个院系的所有课程
-- SELECT * FROM CourseDetailView WHERE department_name = '计算机科学与技术学院';

-- 3. 查询学生的选课成绩
-- SELECT * FROM StudentGradeView WHERE student_id = '9000000000000';

-- 4. 查询好友关系
-- SELECT 
--     s1.name AS student1,
--     s2.name AS student2,
--     f.friendship_date
-- FROM Friendship f
-- JOIN Student s1 ON f.student_id1 = s1.id
-- JOIN Student s2 ON f.student_id2 = s2.id;

-- 5. 查询转账记录
-- SELECT 
--     s1.name AS sender,
--     s2.name AS receiver,
--     t.amount,
--     t.transfer_time
-- FROM Transfer t
-- JOIN Student s1 ON t.sender_id = s1.id
-- JOIN Student s2 ON t.receiver_id = s2.id
-- ORDER BY t.transfer_time DESC;

-- =============================================
-- 完整性检查
-- =============================================

-- 检查所有表的完整性约束
PRAGMA foreign_key_check;

-- 显示数据库统计信息
-- SELECT name, type FROM sqlite_master WHERE type='table';
-- SELECT name, type FROM sqlite_master WHERE type='index';
-- SELECT name, type FROM sqlite_master WHERE type='view';
-- SELECT name, type FROM sqlite_master WHERE type='trigger'; 