# 高校综合信息管理 · 数据库课程项目

基于 Python Tkinter、SQLAlchemy 和 SQLite 的桌面数据库课程项目。关注关系建模、业务 CRUD、学生/管理员操作以及关联数据查询。

## 模块

- `models/models.py`：学生、院系、课程、选课、好友、消息、转账与登录记录等 ORM 实体。
- `controllers/`：学生与管理员业务操作。
- `database/db.py`：数据库引擎、会话和建表入口。
- `main.py`、`ui_theme.py`：桌面界面及主题。
- `database_schema.sql`：历史 SQL 设计文件，运行程序以 ORM 模型为准。

## 本地运行

需要带 Tkinter 的 Python 3.11/3.12，在仓库根目录运行：

```powershell
python -m pip install -r requirements.txt
python main.py
```

演示管理员为 `admin/admin123`。整理版本不包含原学生名单、账号列表、CSV 数据或运行数据库，业务演示需自行创建虚构测试记录。

## 展示边界

这是课程桌面系统，不是生产教务或金融系统。转账模块只用于数据库业务练习；账号、密码校验和事务并发保障需要进一步完善。为保护数据，整理版仅保留主要应用与数据模型，未上传数据导入、个人信息报表和历史测试账号。源码中标识符已替换为演示值。没有引用未经复核的性能提升比例。验证范围见 `VERIFICATION.md`。
