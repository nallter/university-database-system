import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from datetime import datetime
from database.db import init_db, get_db
from controllers.student_controller import StudentController
from controllers.admin_controller import AdminController

# 导入现代化主题
from ui_theme import ModernTheme, FontConfig, SizeConfig, IconConfig, UIUtils, ThemeApplier

# ========== 登录校验用USER_DB ==========
USER_DB = {
    'admin': {'password': 'admin123', 'type': 'admin', 'name': '演示管理员'}
}

# ========== 现代化界面配置 ==========
DEFAULT_FONT = FontConfig.BODY_FONT
TITLE_FONT = FontConfig.TITLE_FONT
BG_COLOR = ModernTheme.BG_PRIMARY
BTN_COLOR = ModernTheme.SECONDARY_COLOR
BTN_FG = ModernTheme.TEXT_WHITE
BTN_ACTIVE_BG = ModernTheme.ACTIVE_COLOR
BTN_PADY = SizeConfig.PADDING_SMALL
BTN_PADX = SizeConfig.PADDING_MEDIUM

# 居中窗口
def center_window(win, width=420, height=350):
    win.update_idletasks()
    screenwidth = win.winfo_screenwidth()
    screenheight = win.winfo_screenheight()
    size = (width, height)
    x = (screenwidth - size[0]) // 2
    y = (screenheight - size[1]) // 2
    win.geometry(f"{size[0]}x{size[1]}+{x}+{y}")

# 现代化按钮创建函数
def create_button(master, text, command=None, style="primary"):
    return UIUtils.create_modern_button(master, text=text, command=command, style=style)

def get_db_session():
    return next(get_db())

# ========== 全局版权信息 ==========
FOOTER_TEXT = "© 2025 智能大学生选课管理系统"

# ========== 菜单图标映射 ==========
MENU_ICONS = {
    "学生功能": IconConfig.ICONS['student'],
    "管理员功能": IconConfig.ICONS['admin'],
    "退出登录": IconConfig.ICONS['logout'],
    "注册": IconConfig.ICONS['add'],
    "选课": IconConfig.ICONS['book'],
    "查看成绩": IconConfig.ICONS['grade'],
    "添加好友": IconConfig.ICONS['friend'],
    "发送消息": IconConfig.ICONS['message'],
    "转账": IconConfig.ICONS['money'],
    "查看个人信息": IconConfig.ICONS['user'],
    "添加院系": IconConfig.ICONS['department'],
    "添加课程": IconConfig.ICONS['add'],
    "更新课程": IconConfig.ICONS['edit'],
    "删除课程": IconConfig.ICONS['delete'],
    "查看课程统计": IconConfig.ICONS['stats'],
    "查看院系统计": IconConfig.ICONS['chart']
}

def create_menu_button(master, text, command=None):
    icon = MENU_ICONS.get(text, "")
    return UIUtils.create_modern_button(master, text=text, icon=icon, command=command, style="secondary")

# ========== 新增提示标签 ==========
def add_hint(master, text, row, column, columnspan=1):
    tk.Label(master, text=text, font=("微软雅黑", 9), fg="#888", bg=BG_COLOR, anchor='w').grid(row=row, column=column, columnspan=columnspan, sticky='w', padx=(2,0))

# ========== 现代化登录页面 ==========
class LoginFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        
        # 主容器 - 直接使用pack布局，简单可靠
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True)
        
        # 顶部空白区域 - 实现垂直居中
        top_spacer = tk.Frame(main_container, bg=BG_COLOR)
        top_spacer.pack(fill='both', expand=True)
        
        # 内容区域
        content_frame = tk.Frame(main_container, bg=BG_COLOR)
        content_frame.pack()
        
        # 顶部标题
        title_label = tk.Label(content_frame, text="智能大学生选课管理系统",
                              font=FontConfig.TITLE_FONT,
                              bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY)
        title_label.pack(pady=(0, 30))
        
        # 创建登录卡片
        login_card, card_content = UIUtils.create_card(
            content_frame, 
            title="用户登录", 
            icon=IconConfig.ICONS['graduation']
        )
        login_card.pack()
        
        # 副标题
        subtitle = tk.Label(card_content, text="欢迎登录系统", 
                           font=FontConfig.SUBTITLE_FONT, 
                           bg=ModernTheme.BG_CARD, 
                           fg=ModernTheme.TEXT_SECONDARY)
        subtitle.pack(pady=(0, SizeConfig.PADDING_LARGE))
        
        # 表单容器 - 设置合适的宽度
        form_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        form_frame.pack(padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_SMALL, fill='x')
        
        # 用户名输入区域
        username_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        username_frame.pack(fill='x', pady=(0, SizeConfig.PADDING_LARGE))
        
        username_label_frame = tk.Frame(username_frame, bg=ModernTheme.BG_CARD)
        username_label_frame.pack(fill='x', pady=(0, 8))
        
        tk.Label(username_label_frame, text="👤", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(username_label_frame, text="账号", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(8, 0))
        
        # 账号输入框 - 美化版
        username_container = tk.Frame(username_frame, bg=ModernTheme.BG_CARD, 
                                     highlightbackground=ModernTheme.BORDER_COLOR, 
                                     highlightthickness=1, bd=0)
        username_container.pack(fill='x', pady=2)
        
        self.entry_user = tk.Entry(username_container, font=FontConfig.BODY_FONT, 
                                  bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_MUTED,
                                  relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_user.pack(fill='x', padx=10, pady=8, ipady=2)
        self.entry_user.insert(0, "请输入账号")
        
        # 账号输入框焦点事件
        def username_focus_in(event):
            username_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
            if self.entry_user.get() == "请输入账号":
                self.entry_user.delete(0, tk.END)
                self.entry_user.config(fg=ModernTheme.TEXT_PRIMARY)
                
        def username_focus_out(event):
            username_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            if not self.entry_user.get():
                self.entry_user.insert(0, "请输入账号")
                self.entry_user.config(fg=ModernTheme.TEXT_MUTED)
        
        # 账号输入框悬停效果
        def username_on_enter(event):
            if not self.entry_user.focus_get() == self.entry_user:
                username_container.config(highlightbackground=ModernTheme.HOVER_COLOR)
                
        def username_on_leave(event):
            if not self.entry_user.focus_get() == self.entry_user:
                username_container.config(highlightbackground=ModernTheme.BORDER_COLOR)
                
        self.entry_user.bind("<FocusIn>", username_focus_in)
        self.entry_user.bind("<FocusOut>", username_focus_out)
        self.entry_user.bind("<Enter>", username_on_enter)
        self.entry_user.bind("<Leave>", username_on_leave)
        
        # 密码输入区域
        password_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        password_frame.pack(fill='x', pady=(0, SizeConfig.PADDING_LARGE))
        
        password_label_frame = tk.Frame(password_frame, bg=ModernTheme.BG_CARD)
        password_label_frame.pack(fill='x', pady=(0, 8))
        
        tk.Label(password_label_frame, text="🔒", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(password_label_frame, text="密码", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(8, 0))
        
        # 密码输入框 - 美化版
        password_container = tk.Frame(password_frame, bg=ModernTheme.BG_CARD, 
                                     highlightbackground=ModernTheme.BORDER_COLOR, 
                                     highlightthickness=1, bd=0)
        password_container.pack(fill='x', pady=2)
        
        self.entry_pwd = tk.Entry(password_container, font=FontConfig.BODY_FONT,
                                 bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_MUTED,
                                 relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_pwd.pack(fill='x', padx=10, pady=8, ipady=2)
        self.entry_pwd.insert(0, "请输入密码")
        
        # 密码输入框焦点事件
        def password_focus_in(event):
            password_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
            if self.entry_pwd.get() == "请输入密码":
                self.entry_pwd.delete(0, tk.END)
                self.entry_pwd.config(fg=ModernTheme.TEXT_PRIMARY, show="*")
                
        def password_focus_out(event):
            password_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            if not self.entry_pwd.get():
                self.entry_pwd.config(show="")
                self.entry_pwd.insert(0, "请输入密码")
                self.entry_pwd.config(fg=ModernTheme.TEXT_MUTED)
        
        # 密码输入框悬停效果
        def password_on_enter(event):
            if not self.entry_pwd.focus_get() == self.entry_pwd:
                password_container.config(highlightbackground=ModernTheme.HOVER_COLOR)
                
        def password_on_leave(event):
            if not self.entry_pwd.focus_get() == self.entry_pwd:
                password_container.config(highlightbackground=ModernTheme.BORDER_COLOR)
                
        self.entry_pwd.bind("<FocusIn>", password_focus_in)
        self.entry_pwd.bind("<FocusOut>", password_focus_out)
        self.entry_pwd.bind("<Enter>", password_on_enter)
        self.entry_pwd.bind("<Leave>", password_on_leave)
        
        # 用户类型选择区域
        type_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        type_frame.pack(fill='x', pady=(0, SizeConfig.PADDING_LARGE))
        
        # 身份选择标题
        type_label_frame = tk.Frame(type_frame, bg=ModernTheme.BG_CARD)
        type_label_frame.pack(fill='x', pady=(0, 12))
        
        tk.Label(type_label_frame, text="👥", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(type_label_frame, text="身份选择", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(8, 0))
        
        # 创建更美观的单选按钮容器
        radio_container = tk.Frame(type_frame, bg=ModernTheme.BG_CARD)
        radio_container.pack(fill='x')
        
        self.user_type = tk.StringVar(value="student")
        
        # 学生选项卡片 - 改进样式
        student_card = tk.Frame(radio_container, bg=ModernTheme.SECONDARY_COLOR, 
                               relief="solid", bd=2, padx=15, pady=12)
        student_card.pack(side='left', padx=(0, 8), fill='x', expand=True)
        
        student_content = tk.Frame(student_card, bg=ModernTheme.SECONDARY_COLOR)
        student_content.pack(fill='x')
        
        tk.Label(student_content, text="🎓", font=FontConfig.HEADER_FONT,
                bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE).pack()
        
        student_radio = tk.Radiobutton(student_content, text="学生", 
                                     variable=self.user_type, value="student", 
                                     bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE,
                                     font=FontConfig.BODY_FONT, selectcolor=ModernTheme.TEXT_WHITE,
                                     relief="flat", bd=0, indicatoron=0)
        student_radio.pack()
        
        # 管理员选项卡片 - 改进样式
        admin_card = tk.Frame(radio_container, bg=ModernTheme.BG_SECONDARY, 
                             relief="solid", bd=1, padx=15, pady=12)
        admin_card.pack(side='left', fill='x', expand=True)
        
        admin_content = tk.Frame(admin_card, bg=ModernTheme.BG_SECONDARY)
        admin_content.pack(fill='x')
        
        tk.Label(admin_content, text="👨‍💼", font=FontConfig.HEADER_FONT,
                bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY).pack()
        
        admin_radio = tk.Radiobutton(admin_content, text="管理员", 
                                   variable=self.user_type, value="admin", 
                                   bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY,
                                   font=FontConfig.BODY_FONT, selectcolor=ModernTheme.SECONDARY_COLOR,
                                   relief="flat", bd=0, indicatoron=0)
        admin_radio.pack()
        
        # 选择效果动画
        def update_selection():
            if self.user_type.get() == "student":
                # 学生选中效果
                student_card.config(bg=ModernTheme.SECONDARY_COLOR, bd=2, relief="solid")
                student_content.config(bg=ModernTheme.SECONDARY_COLOR)
                student_radio.config(bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE)
                for widget in student_content.winfo_children():
                    if isinstance(widget, tk.Label):
                        widget.config(bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE)
                
                # 管理员未选中效果
                admin_card.config(bg=ModernTheme.BG_SECONDARY, bd=1, relief="solid")
                admin_content.config(bg=ModernTheme.BG_SECONDARY)
                admin_radio.config(bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY)
                for widget in admin_content.winfo_children():
                    if isinstance(widget, tk.Label):
                        widget.config(bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY)
            else:
                # 管理员选中效果
                admin_card.config(bg=ModernTheme.SECONDARY_COLOR, bd=2, relief="solid")
                admin_content.config(bg=ModernTheme.SECONDARY_COLOR)
                admin_radio.config(bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE)
                for widget in admin_content.winfo_children():
                    if isinstance(widget, tk.Label):
                        widget.config(bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE)
                
                # 学生未选中效果
                student_card.config(bg=ModernTheme.BG_SECONDARY, bd=1, relief="solid")
                student_content.config(bg=ModernTheme.BG_SECONDARY)
                student_radio.config(bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY)
                for widget in student_content.winfo_children():
                    if isinstance(widget, tk.Label):
                        widget.config(bg=ModernTheme.BG_SECONDARY, fg=ModernTheme.TEXT_PRIMARY)
        
        # 绑定选择事件
        student_radio.config(command=update_selection)
        admin_radio.config(command=update_selection)
        
        # 添加点击卡片也能选择的功能
        def select_student(event):
            self.user_type.set("student")
            update_selection()
        
        def select_admin(event):
            self.user_type.set("admin")
            update_selection()
        
        student_card.bind("<Button-1>", select_student)
        student_content.bind("<Button-1>", select_student)
        admin_card.bind("<Button-1>", select_admin)
        admin_content.bind("<Button-1>", select_admin)
        
        # 初始化选择效果
        update_selection()
        
        # 登录按钮区域
        login_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        login_frame.pack(fill='x', pady=(SizeConfig.PADDING_XLARGE, SizeConfig.PADDING_MEDIUM))
        
        # 登录按钮
        def do_login():
            username = self.entry_user.get().strip()
            password = self.entry_pwd.get().strip()
            utype = self.user_type.get()
            
            if not username or username == "请输入账号":
                messagebox.showerror("登录失败", "请输入账号")
                return
                
            if not password or password == "请输入密码":
                messagebox.showerror("登录失败", "请输入密码")
                return
            
            if utype == "admin":
                if username == "admin" and password == "admin123":
                    app.login_success(username, "admin")
                else:
                    messagebox.showerror("登录失败", "管理员账号或密码错误")
            else:
                if not (username.isdigit() and len(username) == 13):
                    messagebox.showerror("登录失败", "学生账号必须为13位数字")
                    return
                if username in USER_DB and USER_DB[username]['password'] == password and USER_DB[username]['type'] == 'student':
                    app.login_success(username, "student")
                else:
                    messagebox.showerror("登录失败", "学生账号或密码错误")
        
        # 高级登录按钮
        login_button_container = tk.Frame(login_frame, bg=ModernTheme.BG_CARD)
        login_button_container.pack(fill='x', pady=10)
        
        login_button = tk.Button(login_button_container, text="🔐 立即登录", font=FontConfig.BUTTON_FONT,
                               bg=ModernTheme.SECONDARY_COLOR, fg=ModernTheme.TEXT_WHITE,
                               relief="flat", bd=0, cursor="hand2", command=do_login,
                               pady=12, borderwidth=0)
        login_button.pack(fill='x', ipady=2)
        
        # 添加按钮阴影效果
        shadow_frame = tk.Frame(login_frame, bg=ModernTheme.SECONDARY_COLOR, height=4)
        shadow_frame.place(relx=0.5, rely=0.5, relwidth=0.97, y=12, anchor='center', height=2, bordermode='outside')
        shadow_frame.lower()
        
        # 登录按钮悬停效果
        def on_login_enter(event):
            login_button.config(bg=ModernTheme.PRIMARY_COLOR)
        
        def on_login_leave(event):
            login_button.config(bg=ModernTheme.SECONDARY_COLOR)
        
        login_button.bind("<Enter>", on_login_enter)
        login_button.bind("<Leave>", on_login_leave)
        
        # 绑定回车键
        def on_enter_key(event):
            do_login()
        
        self.bind_all("<Return>", on_enter_key)
        
        # 提示信息区域
        info_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        info_frame.pack(fill='x', pady=(SizeConfig.PADDING_LARGE, 0))
        
        # 分割线
        separator = tk.Frame(info_frame, bg=ModernTheme.DIVIDER_COLOR, height=1)
        separator.pack(fill='x', pady=(SizeConfig.PADDING_MEDIUM, SizeConfig.PADDING_LARGE))
        
        # 登录提示标题
        info_title_frame = tk.Frame(info_frame, bg=ModernTheme.BG_CARD)
        info_title_frame.pack(fill='x', pady=(0, SizeConfig.PADDING_MEDIUM))
        
        tk.Label(info_title_frame, text="💡", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(info_title_frame, text="登录提示", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(8, 0))
        
        # 提示信息卡片
        tip_card = tk.Frame(info_frame, bg=ModernTheme.BG_PRIMARY, relief="solid", bd=1, padx=15, pady=12)
        tip_card.pack(fill='x')
        
        # 管理员登录提示
        admin_tip = tk.Frame(tip_card, bg=ModernTheme.BG_PRIMARY)
        admin_tip.pack(fill='x', pady=(0, 8))
        
        tk.Label(admin_tip, text="👨‍💼", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(admin_tip, text="管理员: admin/admin123", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(5, 0))
        
        # 学生登录提示
        student_tip = tk.Frame(tip_card, bg=ModernTheme.BG_PRIMARY)
        student_tip.pack(fill='x', pady=(0, 8))
        
        tk.Label(student_tip, text="👨‍🎓", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(student_tip, text="测试学生1: 1111111111111/123456", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(5, 0))
        
        # 学生2登录提示
        student2_tip = tk.Frame(tip_card, bg=ModernTheme.BG_PRIMARY)
        student2_tip.pack(fill='x')
        
        tk.Label(student2_tip, text="👩‍🎓", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(student2_tip, text="测试学生2: 2222222222222/123456", font=FontConfig.CAPTION_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(5, 0))
        
        # 绑定回车键到输入框
        self.entry_user.bind('<Return>', on_enter_key)
        self.entry_pwd.bind('<Return>', on_enter_key)
        
        # 底部空白区域 - 实现垂直居中
        bottom_spacer = tk.Frame(main_container, bg=BG_COLOR)
        bottom_spacer.pack(fill='both', expand=True)
        
        # 版权信息 - 固定在底部
        copyright_label = tk.Label(main_container, text="© 2025 智能大学生选课管理系统",
                                  font=FontConfig.CAPTION_FONT,
                                  bg=BG_COLOR, fg=ModernTheme.TEXT_SECONDARY)
        copyright_label.pack(side='bottom', pady=20)

# ========== 现代化主应用框架 ==========
class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("智能大学生选课管理系统")
        self.configure(bg=BG_COLOR)
        center_window(self, 1200, 700)  # 增大窗口尺寸
        self.resizable(True, True)  # 允许调整大小
        
        # 应用现代化主题
        ThemeApplier.apply_modern_theme()
        
        # 用户状态
        self.current_user = None
        self.user_type = None
        
        # 创建主布局
        self.create_main_layout()
        
        # 显示登录页面
        self.show_login()
    
    def create_main_layout(self):
        """创建主布局"""
        # 顶部标题栏
        self.header_frame = tk.Frame(self, bg=ModernTheme.BG_HEADER, height=60)
        self.header_frame.pack(fill='x')
        self.header_frame.pack_propagate(False)
        
        # 标题
        title_label = tk.Label(self.header_frame, 
                              text="智能大学生选课管理系统",
                              font=FontConfig.TITLE_FONT,
                              bg=ModernTheme.BG_HEADER,
                              fg=ModernTheme.TEXT_WHITE)
        title_label.pack(side='left', padx=SizeConfig.PADDING_LARGE, pady=SizeConfig.PADDING_MEDIUM)
        
        # 用户信息区域
        self.user_info_frame = tk.Frame(self.header_frame, bg=ModernTheme.BG_HEADER)
        self.user_info_frame.pack(side='right', padx=SizeConfig.PADDING_LARGE, pady=SizeConfig.PADDING_MEDIUM)
        
        # 主内容区域
        self.main_container = tk.Frame(self, bg=BG_COLOR)
        self.main_container.pack(fill='both', expand=True)
        
        # 侧边栏
        self.sidebar_frame = tk.Frame(self.main_container, bg=ModernTheme.BG_SIDEBAR, width=250)
        self.sidebar_frame.pack(side='left', fill='y')
        self.sidebar_frame.pack_propagate(False)
        
        # 内容区域
        self.content_frame = tk.Frame(self.main_container, bg=BG_COLOR)
        self.content_frame.pack(side='right', fill='both', expand=True)
        
        # 底部状态栏
        self.footer = tk.Label(self, text=FOOTER_TEXT, 
                              font=FontConfig.CAPTION_FONT, 
                              fg=ModernTheme.TEXT_MUTED, 
                              bg=BG_COLOR)
        self.footer.pack(side='bottom', pady=SizeConfig.PADDING_SMALL)
        
        # 当前页面
        self.current_page = None

    def show_login(self):
        """显示登录页面"""
        # 隐藏侧边栏和用户信息
        self.sidebar_frame.pack_forget()
        
        # 清空用户信息
        for widget in self.user_info_frame.winfo_children():
            widget.destroy()
        
        # 清空当前页面
        if self.current_page:
            self.current_page.destroy()
            
        # 显示登录页面
        self.current_page = LoginFrame(self.content_frame, self)
        self.current_page.pack(fill='both', expand=True)

    def login_success(self, username, user_type):
        """登录成功处理"""
        self.current_user = username
        self.user_type = user_type
        
        # 更新用户信息显示
        self.update_user_info()
        
        # 显示侧边栏
        self.sidebar_frame.pack(side='left', fill='y')
        
        # 创建菜单
        self.create_menu()
        
        # 显示主页面
        self.show_page(MainMenuFrame)

    def update_user_info(self):
        """更新用户信息显示"""
        # 清空现有内容
        for widget in self.user_info_frame.winfo_children():
            widget.destroy()
        
        # 用户角色图标
        role_icon = IconConfig.ICONS['admin'] if self.user_type == "admin" else IconConfig.ICONS['student']
        role_text = "管理员" if self.user_type == "admin" else "学生"
        
        # 用户信息标签
        user_label = tk.Label(self.user_info_frame,
                             text=f"{role_icon} {role_text}: {self.current_user}",
                             font=FontConfig.BODY_FONT,
                             bg=ModernTheme.BG_HEADER,
                             fg=ModernTheme.TEXT_WHITE)
        user_label.pack(side='left', padx=(0, SizeConfig.PADDING_MEDIUM))
        
        # 退出按钮
        logout_btn = UIUtils.create_modern_button(self.user_info_frame,
                                                 text="退出",
                                                 icon=IconConfig.ICONS['logout'],
                                                 command=self.logout,
                                                 style="danger")
        logout_btn.pack(side='right')

    def logout(self):
        """退出登录"""
        self.current_user = None
        self.user_type = None
        self.show_login()

    def create_menu(self):
        """创建侧边栏菜单"""
        # 清空现有菜单
        for widget in self.sidebar_frame.winfo_children():
            widget.destroy()
        
        # 菜单标题
        menu_title = tk.Label(self.sidebar_frame,
                             text=f"{IconConfig.ICONS['setting']} 功能菜单",
                             font=FontConfig.HEADER_FONT,
                             bg=ModernTheme.BG_SIDEBAR,
                             fg=ModernTheme.TEXT_WHITE)
        menu_title.pack(fill='x', padx=SizeConfig.PADDING_MEDIUM, pady=(SizeConfig.PADDING_LARGE, SizeConfig.PADDING_MEDIUM))
        
        # 分割线
        separator = tk.Frame(self.sidebar_frame, bg=ModernTheme.DIVIDER_COLOR, height=1)
        separator.pack(fill='x', padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_SMALL)
        
        # 菜单容器
        menu_container = tk.Frame(self.sidebar_frame, bg=ModernTheme.BG_SIDEBAR)
        menu_container.pack(fill='both', expand=True, padx=SizeConfig.PADDING_MEDIUM)
        
        # 根据用户类型创建菜单项
        if self.user_type == "student":
            self.create_student_menu(menu_container)
        elif self.user_type == "admin":
            self.create_admin_menu(menu_container)
    
    def create_student_menu(self, container):
        """创建学生菜单"""
        menu_items = [
            ("主页", "home", lambda: self.show_page(StudentMenuFrame)),
            ("选课", "book", lambda: self.show_page(EnrollCourseFrame)),
            ("查看成绩", "grade", lambda: self.show_page(ViewGradeFrame)),
            ("添加好友", "friend", lambda: self.show_page(AddFriendFrame)),
            ("发送消息", "message", lambda: self.show_page(SendMessageFrame)),
            ("转账", "money", lambda: self.show_page(TransferFrame)),
            ("消息记录", "history", lambda: self.show_page(MessageHistoryFrame)),
            ("转账记录", "chart", lambda: self.show_page(TransferHistoryFrame)),
            ("个人信息", "user", lambda: self.show_page(ViewInfoFrame)),
            ("修改密码", "lock", lambda: self.show_page(ChangePasswordFrame))
        ]
        
        for text, icon_key, command in menu_items:
            btn = self.create_sidebar_button(container, text, icon_key, command)
            btn.pack(fill='x', pady=2)
    
    def create_admin_menu(self, container):
        """创建管理员菜单"""
        menu_items = [
            ("主页", "home", lambda: self.show_page(AdminMenuFrame)),
            ("注册学生", "add", lambda: self.show_page(AdminRegisterStudentFrame)),
            ("查看学生", "user", lambda: self.show_page(ViewAllStudentsFrame)),
            ("全部课程", "book", lambda: self.show_page(AllCoursesFrame)),
            ("添加院系", "department", lambda: self.show_page(AddDepartmentFrame)),
            ("添加课程", "add", lambda: self.show_page(AddCourseFrame)),
            ("更新课程", "edit", lambda: self.show_page(UpdateCourseFrame)),
            ("删除课程", "delete", lambda: self.show_page(DeleteCourseFrame)),
            ("课程统计", "stats", lambda: self.show_page(CourseStatsFrame)),
            ("院系统计", "chart", lambda: self.show_page(DeptStatsFrame)),
            ("消息记录", "history", lambda: self.show_page(MessageHistoryFrame)),
            ("转账记录", "money", lambda: self.show_page(TransferHistoryFrame)),
            ("修改密码", "lock", lambda: self.show_page(ChangePasswordFrame))
        ]
        
        for text, icon_key, command in menu_items:
            btn = self.create_sidebar_button(container, text, icon_key, command)
            btn.pack(fill='x', pady=2)
    
    def create_sidebar_button(self, parent, text, icon_key, command):
        """创建侧边栏按钮"""
        icon = IconConfig.ICONS.get(icon_key, "")
        
        btn = tk.Button(parent,
                       text=f"  {icon} {text}",
                       command=command,
                       font=FontConfig.BODY_FONT,
                       bg=ModernTheme.BG_SIDEBAR,
                       fg=ModernTheme.TEXT_WHITE,
                       relief="flat",
                       bd=0,
                       cursor="hand2",
                       anchor='w',
                       padx=SizeConfig.PADDING_MEDIUM,
                       pady=SizeConfig.PADDING_SMALL)
        
        # 悬停效果
        def on_enter(e):
            btn.config(bg=ModernTheme.PRIMARY_COLOR)
        
        def on_leave(e):
            btn.config(bg=ModernTheme.BG_SIDEBAR)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        return btn

    def show_page(self, page_class):
        """显示指定页面"""
        if self.current_page:
            self.current_page.destroy()
            
        # 权限校验
        page_name = page_class.__name__
        if page_name in [
            "StudentMenuFrame", "RegisterStudentFrame", "EnrollCourseFrame", "ViewGradeFrame",
            "AddFriendFrame", "SendMessageFrame", "TransferFrame", "ViewInfoFrame"
        ]:
            if self.user_type != "student":
                messagebox.showerror("无权限", "请用学生账号登录")
                return self.show_page(MainMenuFrame)
                
        if page_name in [
            "AdminMenuFrame", "AddDepartmentFrame", "AddCourseFrame", "UpdateCourseFrame",
            "DeleteCourseFrame", "CourseStatsFrame", "DeptStatsFrame", "AllCoursesFrame",
            "ViewAllStudentsFrame"
        ]:
            if self.user_type != "admin":
                messagebox.showerror("无权限", "请用管理员账号登录")
                return self.show_page(MainMenuFrame)
                
        # 创建并显示页面
        self.current_page = page_class(self.content_frame, self)
        self.current_page.pack(fill='both', expand=True, padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_MEDIUM)
    
    def show_page_by_name(self, page_name):
        """根据页面名称显示页面（为了兼容性）"""
        page_map = {
            "StudentMenuFrame": StudentMenuFrame,
            "AdminMenuFrame": AdminMenuFrame,
            "EnrollCourseFrame": EnrollCourseFrame,
            "ViewGradeFrame": ViewGradeFrame,
            "AddFriendFrame": AddFriendFrame,
            "SendMessageFrame": SendMessageFrame,
            "TransferFrame": TransferFrame,
            "MessageHistoryFrame": MessageHistoryFrame,
            "TransferHistoryFrame": TransferHistoryFrame,
            "ViewInfoFrame": ViewInfoFrame,
            "CourseStatsFrame": CourseStatsFrame,
            "DeptStatsFrame": DeptStatsFrame
        }
        
        page_class = page_map.get(page_name)
        if page_class:
            self.show_page(page_class)

# ========== 现代化主菜单 ==========
class MainMenuFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        self.create_welcome_interface()
    
    def create_welcome_interface(self):
        """创建欢迎界面"""
        # 主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=SizeConfig.PADDING_XLARGE, pady=SizeConfig.PADDING_XLARGE)
        
        # 欢迎卡片
        welcome_card, card_content = UIUtils.create_card(
            main_container,
            title="欢迎使用智能选课系统",
            icon=IconConfig.ICONS['graduation']
        )
        welcome_card.pack(fill='x', pady=(0, SizeConfig.PADDING_LARGE))
        
        # 欢迎消息
        role_text = "管理员" if self.app.user_type == "admin" else "学生"
        welcome_text = f"您好，{role_text} {self.app.current_user}！\n请从左侧菜单选择您需要的功能。"
        
        welcome_label = tk.Label(card_content,
                                text=welcome_text,
                                font=FontConfig.BODY_FONT,
                                bg=ModernTheme.BG_CARD,
                                fg=ModernTheme.TEXT_SECONDARY,
                                justify='center')
        welcome_label.pack(pady=SizeConfig.PADDING_MEDIUM)
        
        # 快捷功能区域
        shortcuts_frame = tk.Frame(main_container, bg=BG_COLOR)
        shortcuts_frame.pack(fill='x', pady=SizeConfig.PADDING_LARGE)
        
        shortcuts_title = tk.Label(shortcuts_frame,
                                  text=f"{IconConfig.ICONS['star']} 快捷功能",
                                  font=FontConfig.HEADER_FONT,
                                  bg=BG_COLOR,
                                  fg=ModernTheme.TEXT_PRIMARY)
        shortcuts_title.pack(anchor='w', pady=(0, SizeConfig.PADDING_MEDIUM))
        
        # 创建快捷按钮网格
        shortcuts_grid = tk.Frame(shortcuts_frame, bg=BG_COLOR)
        shortcuts_grid.pack(fill='x')
        
        if self.app.user_type == "student":
            self.create_student_shortcuts(shortcuts_grid)
        else:
            self.create_admin_shortcuts(shortcuts_grid)
        
        # 系统信息卡片
        info_card, info_content = UIUtils.create_card(
            main_container,
            title="系统信息",
            icon=IconConfig.ICONS['info'],
            width=600,
            height=150
        )
        info_card.pack(pady=SizeConfig.PADDING_LARGE)
        
        # 系统统计信息
        self.create_system_info(info_content)
    
    def create_student_shortcuts(self, parent):
        """创建学生快捷功能"""
        shortcuts = [
            ("选课", "book", lambda: self.app.show_page(EnrollCourseFrame)),
            ("查看成绩", "grade", lambda: self.app.show_page(ViewGradeFrame)),
            ("添加好友", "friend", lambda: self.app.show_page(AddFriendFrame)),
            ("发送消息", "message", lambda: self.app.show_page(SendMessageFrame)),
            ("转账", "money", lambda: self.app.show_page(TransferFrame)),
            ("消息记录", "history", lambda: self.app.show_page(MessageHistoryFrame)),
            ("转账记录", "chart", lambda: self.app.show_page(TransferHistoryFrame)),
            ("个人信息", "user", lambda: self.app.show_page(ViewInfoFrame))
        ]
        
        # 创建两行快捷方式，每行3个
        for i, (text, icon_key, command) in enumerate(shortcuts):
            row = i // 3
            col = i % 3
            btn = UIUtils.create_modern_button(parent,
                                              text=text,
                                              icon=IconConfig.ICONS[icon_key],
                                              command=command,
                                              style="primary")
            btn.grid(row=row, column=col, padx=SizeConfig.PADDING_SMALL, pady=SizeConfig.PADDING_SMALL, sticky='ew')
            parent.grid_columnconfigure(col, weight=1)
    
    def create_admin_shortcuts(self, parent):
        """创建管理员快捷功能"""
        shortcuts = [
            ("课程统计", "stats", lambda: self.app.show_page(CourseStatsFrame)),
            ("注册学生", "add", lambda: self.app.show_page(AdminRegisterStudentFrame)),
            ("添加课程", "book", lambda: self.app.show_page(AddCourseFrame)),
            ("院系统计", "chart", lambda: self.app.show_page(DeptStatsFrame)),
            ("消息记录", "history", lambda: self.app.show_page(MessageHistoryFrame)),
            ("转账记录", "money", lambda: self.app.show_page(TransferHistoryFrame))
        ]
        
        for i, (text, icon_key, command) in enumerate(shortcuts):
            btn = UIUtils.create_modern_button(parent,
                                              text=text,
                                              icon=IconConfig.ICONS[icon_key],
                                              command=command,
                                              style="success")
            btn.grid(row=0, column=i, padx=SizeConfig.PADDING_SMALL, pady=SizeConfig.PADDING_SMALL, sticky='ew')
            parent.grid_columnconfigure(i, weight=1)
    
    def create_system_info(self, parent):
        """创建系统信息"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Student, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 获取统计数据
            total_courses = session.query(func.count(Course.id)).scalar() or 0
            total_depts = session.query(func.count(Department.id)).scalar() or 0
            total_enrollments = session.query(func.count(Enrollment.id)).scalar() or 0
            
            session.close()
            
            # 显示统计信息
            info_text = f"📚 课程总数: {total_courses}   🏢 院系总数: {total_depts}   👥 选课总数: {total_enrollments}"
            
            info_label = tk.Label(parent,
                                 text=info_text,
                                 font=FontConfig.BODY_FONT,
                                 bg=ModernTheme.BG_CARD,
                                 fg=ModernTheme.TEXT_SECONDARY)
            info_label.pack(pady=SizeConfig.PADDING_MEDIUM)
            
        except Exception as e:
            error_label = tk.Label(parent,
                                 text="系统信息加载中...",
                                 font=FontConfig.BODY_FONT,
                                 bg=ModernTheme.BG_CARD,
                                 fg=ModernTheme.TEXT_MUTED)
            error_label.pack(pady=SizeConfig.PADDING_MEDIUM)

# ========== 学生菜单Frame ==========
class StudentMenuFrame(MainMenuFrame):
    """学生菜单继承主菜单，添加学生特色功能"""
    pass

# ========== 管理员菜单Frame ==========
class AdminMenuFrame(MainMenuFrame):
    """管理员菜单继承主菜单，添加管理员特色功能"""
    pass

# ========== 各功能页面Frame（以注册为例，其余同理迁移） ==========
class RegisterStudentFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        tk.Label(self, text="📝 学生注册", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        for i in range(4):
            self.grid_rowconfigure(i, pad=12)
        self.grid_columnconfigure(0, pad=16)
        self.grid_columnconfigure(1, pad=16)
        tk.Label(self, text="学号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_id = tk.Entry(self, font=DEFAULT_FONT, width=22)
        entry_id.grid(row=1, column=1, sticky='w')
        add_hint(self, "13位数字", 2, 1)
        tk.Label(self, text="姓名:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=3, column=0, sticky='e')
        entry_name = tk.Entry(self, font=DEFAULT_FONT, width=22)
        entry_name.grid(row=3, column=1, sticky='w')
        add_hint(self, "真实姓名", 4, 1)
        tk.Label(self, text="出生日期:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=5, column=0, sticky='e')
        birth_var = tk.StringVar()
        entry_birth = tk.Entry(self, font=DEFAULT_FONT, width=16, textvariable=birth_var, state='readonly')
        entry_birth.grid(row=5, column=1, sticky='w')
        def choose_date():
            import tkinter.simpledialog as sd
            import calendar
            y = sd.askinteger("选择年份", "请输入年份(如2000)", initialvalue=2000, minvalue=1900, maxvalue=2100, parent=self)
            if y is None: return
            m = sd.askinteger("选择月份", "请输入月份(1-12)", initialvalue=1, minvalue=1, maxvalue=12, parent=self)
            if m is None: return
            max_day = calendar.monthrange(y, m)[1]
            d = sd.askinteger("选择日期", f"请输入日期(1-{max_day})", initialvalue=1, minvalue=1, maxvalue=max_day, parent=self)
            if d is None: return
            birth_var.set(f"{y:04d}-{m:02d}-{d:02d}")
        create_button(self, "选择日期", choose_date).grid(row=5, column=1, sticky='e')
        add_hint(self, "点击选择，格式YYYY-MM-DD", 6, 1)
        tk.Label(self, text="身份证号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=7, column=0, sticky='e')
        entry_card = tk.Entry(self, font=DEFAULT_FONT, width=22)
        entry_card.grid(row=7, column=1, sticky='w')
        add_hint(self, "18位身份证号", 8, 1)
        def submit():
            student_id = entry_id.get()
            name = entry_name.get()
            birth_date_str = birth_var.get()
            id_card = entry_card.get()
            if not student_id:
                messagebox.showerror("错误", "学号不能为空")
                return
            if not (len(id_card) == 18):
                messagebox.showerror("错误", "身份证号必须为18位")
                return
            try:
                birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("错误", "出生日期格式应为YYYY-MM-DD")
                return
            db = get_db_session()
            student_controller = StudentController(db)
            student = student_controller.register_student(student_id, name, birth_date, id_card, None)
            messagebox.showinfo("成功", f"注册成功！学生ID: {student.id}")
            app.show_page(StudentMenuFrame)
        create_button(self, "提交注册", submit).grid(row=9, column=0, columnspan=2, pady=18)
        create_menu_button(self, "返回", lambda: app.show_page(StudentMenuFrame)).grid(row=10, column=0, columnspan=2, pady=(0, 10))

# ========== 增强版选课系统 ==========
class EnrollCourseFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=800, height=600)
        self.pack_propagate(False)
        self.app = app
        self.selected_courses = []
        self.create_enhanced_interface()
        self.load_courses()
    
    def create_enhanced_interface(self):
        # 标题
        title_frame = tk.Frame(self, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=10)
        tk.Label(title_frame, text="🎓 智能选课系统", font=("微软雅黑", 20, "bold"), 
                bg=BG_COLOR, fg="#2d3a4b").pack()
        
        # 主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=20)
        
        # 左侧：搜索和筛选
        left_frame = tk.Frame(main_container, bg="#e3edfa", relief="ridge", bd=2, width=200)
        left_frame.pack(side='left', fill='y', padx=(0, 10))
        left_frame.pack_propagate(False)
        
        # 搜索区域
        search_frame = tk.Frame(left_frame, bg="#e3edfa")
        search_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(search_frame, text="🔍 课程搜索", font=("微软雅黑", 12, "bold"), 
                bg="#e3edfa").pack(anchor='w')
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                              font=("微软雅黑", 10), width=18)
        search_entry.pack(fill='x', pady=(5, 0))
        search_entry.bind('<KeyRelease>', self.on_search)
        
        # 院系筛选
        dept_frame = tk.Frame(left_frame, bg="#e3edfa")
        dept_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(dept_frame, text="🏢 院系筛选", font=("微软雅黑", 12, "bold"), 
                bg="#e3edfa").pack(anchor='w')
        
        self.dept_var = tk.StringVar(value="全部院系")
        from tkinter import ttk
        self.dept_combo = ttk.Combobox(dept_frame, textvariable=self.dept_var, 
                                      font=("微软雅黑", 9), width=16)
        self.dept_combo.pack(fill='x', pady=(5, 0))
        self.dept_combo.bind('<<ComboboxSelected>>', self.on_dept_filter)
        
        # 推荐按钮
        recommend_frame = tk.Frame(left_frame, bg="#e3edfa")
        recommend_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(recommend_frame, text="💡 智能推荐", font=("微软雅黑", 12, "bold"), 
                bg="#e3edfa").pack(anchor='w')
        
        create_button(recommend_frame, "获取推荐", self.get_recommendations).pack(fill='x', pady=(5, 0))
        
        # 中间：课程列表
        middle_frame = tk.Frame(main_container, bg=BG_COLOR)
        middle_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(middle_frame, text="📚 课程列表", font=("微软雅黑", 14, "bold"), 
                bg=BG_COLOR, fg="#2d3a4b").pack(anchor='w', pady=(0, 10))
        
        # 创建课程列表
        list_frame = tk.Frame(middle_frame)
        list_frame.pack(fill='both', expand=True)
        
        from tkinter import ttk
        columns = ('课程号', '课程名称', '院系', '学分', '热度')
        self.course_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.course_tree.heading(col, text=col)
        
        self.course_tree.column('课程号', width=80)
        self.course_tree.column('课程名称', width=200)
        self.course_tree.column('院系', width=120)
        self.course_tree.column('学分', width=60)
        self.course_tree.column('热度', width=60)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.course_tree.yview)
        self.course_tree.configure(yscrollcommand=scrollbar.set)
        
        self.course_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.course_tree.bind('<Double-1>', self.on_course_select)
        
        # 右侧：已选课程
        right_frame = tk.Frame(main_container, bg="#e3edfa", relief="ridge", bd=2, width=200)
        right_frame.pack(side='right', fill='y')
        right_frame.pack_propagate(False)
        
        selected_frame = tk.Frame(right_frame, bg="#e3edfa")
        selected_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        tk.Label(selected_frame, text="✅ 已选课程", font=("微软雅黑", 12, "bold"), 
                bg="#e3edfa").pack(anchor='w')
        
        self.selected_listbox = tk.Listbox(selected_frame, width=20, height=12,
                                          font=("微软雅黑", 9))
        self.selected_listbox.pack(fill='both', expand=True, pady=(5, 0))
        
        # 学分统计
        self.credit_label = tk.Label(selected_frame, text="总学分: 0", 
                                   font=("微软雅黑", 10, "bold"), bg="#e3edfa", fg="#2d3a4b")
        self.credit_label.pack(pady=5)
        
        # 操作按钮
        btn_frame = tk.Frame(right_frame, bg="#e3edfa")
        btn_frame.pack(fill='x', padx=10, pady=10)
        
        create_button(btn_frame, "移除选中", self.remove_selected).pack(fill='x', pady=2)
        create_button(btn_frame, "确认选课", self.confirm_selection).pack(fill='x', pady=2)
        create_menu_button(btn_frame, "返回", lambda: self.app.show_page(StudentMenuFrame)).pack(fill='x', pady=2)
    
    def load_courses(self):
        """加载课程数据"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 获取所有课程
            courses = session.query(Course, Department.name)\
                     .join(Department)\
                     .order_by(Course.course_id).all()
            
            # 获取课程热度
            enrollment_counts = {}
            enrollments = session.query(
                Course.id,
                func.count(Enrollment.id).label('count')
            ).outerjoin(Enrollment).group_by(Course.id).all()
            
            for course_id, count in enrollments:
                enrollment_counts[course_id] = count
            
            # 清空现有数据
            for item in self.course_tree.get_children():
                self.course_tree.delete(item)
            
            # 填充课程数据
            self.all_courses = []
            for course, dept_name in courses:
                heat = enrollment_counts.get(course.id, 0)
                heat_level = "🔥" * min(int(heat / 2) + 1, 5) if heat > 0 else "⭐"
                
                item_data = {
                    'course': course,
                    'dept_name': dept_name,
                    'heat': heat
                }
                self.all_courses.append(item_data)
                
                self.course_tree.insert('', 'end', values=(
                    course.course_id,
                    course.name,
                    dept_name,
                    f"{course.credits:.1f}",
                    heat_level
                ))
            
            # 加载院系列表
            departments = session.query(Department.name).distinct().order_by(Department.name).all()
            dept_list = ["全部院系"] + [dept[0] for dept in departments]
            self.dept_combo['values'] = dept_list
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"加载课程数据失败: {e}")
    
    def on_search(self, event=None):
        """搜索课程"""
        search_term = self.search_var.get().lower()
        self.filter_courses(search_term=search_term)
    
    def on_dept_filter(self, event=None):
        """按院系筛选"""
        selected_dept = self.dept_var.get()
        self.filter_courses(dept_filter=selected_dept)
    
    def filter_courses(self, search_term="", dept_filter="全部院系"):
        """筛选课程"""
        for item in self.course_tree.get_children():
            self.course_tree.delete(item)
        
        for item_data in self.all_courses:
            course = item_data['course']
            dept_name = item_data['dept_name']
            heat = item_data['heat']
            
            if search_term and search_term not in course.name.lower():
                continue
            
            if dept_filter != "全部院系" and dept_name != dept_filter:
                continue
            
            heat_level = "🔥" * min(int(heat / 2) + 1, 5) if heat > 0 else "⭐"
            
            self.course_tree.insert('', 'end', values=(
                course.course_id,
                course.name,
                dept_name,
                f"{course.credits:.1f}",
                heat_level
            ))
    
    def on_course_select(self, event):
        """选择课程"""
        selection = self.course_tree.selection()
        if not selection:
            return
        
        item = self.course_tree.item(selection[0])
        course_id = item['values'][0]
        course_name = item['values'][1]
        credits = float(item['values'][3])
        
        # 检查是否已选择
        for selected_course in self.selected_courses:
            if selected_course['id'] == course_id:
                messagebox.showwarning("提示", "该课程已在选课列表中！")
                return
        
        # 添加到选中列表
        course_info = {
            'id': course_id,
            'name': course_name,
            'credits': credits
        }
        self.selected_courses.append(course_info)
        
        # 更新显示
        self.update_selected_display()
        messagebox.showinfo("成功", f"已添加课程：{course_name}")
    
    def update_selected_display(self):
        """更新已选课程显示"""
        self.selected_listbox.delete(0, tk.END)
        total_credits = 0
        
        for course in self.selected_courses:
            display_text = f"{course['name']} ({course['credits']}学分)"
            self.selected_listbox.insert(tk.END, display_text)
            total_credits += course['credits']
        
        self.credit_label.config(text=f"总学分: {total_credits:.1f}")
        
        # 学分警告
        if total_credits > 25:
            self.credit_label.config(fg="red")
        elif total_credits < 12:
            self.credit_label.config(fg="orange")
        else:
            self.credit_label.config(fg="#2d3a4b")
    
    def remove_selected(self):
        """移除选中的课程"""
        selection = self.selected_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择要移除的课程！")
            return
        
        index = selection[0]
        removed_course = self.selected_courses.pop(index)
        self.update_selected_display()
        messagebox.showinfo("成功", f"已移除课程：{removed_course['name']}")
    
    def get_recommendations(self):
        """获取推荐课程"""
        try:
            from sqlalchemy.orm import sessionmaker
            from models.models import Course, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            student_id = int(self.app.current_user)
            
            # 获取学生已选课程的院系分布
            student_depts = session.query(Course.department_id)\
                           .join(Enrollment)\
                           .filter(Enrollment.student_id == student_id).distinct().all()
            
            if not student_depts:
                # 推荐基础课程
                basic_courses = ['高等数学', '大学物理', '英语', '思想道德修养与法律基础']
                recommended = session.query(Course)\
                             .filter(Course.name.in_(basic_courses)).limit(5).all()
            else:
                # 推荐同院系的其他课程
                dept_ids = [dept[0] for dept in student_depts]
                enrolled_courses = session.query(Course.id)\
                                  .join(Enrollment)\
                                  .filter(Enrollment.student_id == student_id).all()
                enrolled_ids = [c[0] for c in enrolled_courses]
                
                recommended = session.query(Course)\
                             .filter(Course.department_id.in_(dept_ids))\
                             .filter(~Course.id.in_(enrolled_ids))\
                             .limit(5).all()
            
            session.close()
            
            if recommended:
                self.show_recommendation_window(recommended)
            else:
                messagebox.showinfo("推荐课程", "暂无推荐课程")
                
        except Exception as e:
            messagebox.showerror("错误", f"获取推荐课程失败: {e}")
    
    def show_recommendation_window(self, courses):
        """显示推荐课程窗口"""
        window = tk.Toplevel(self)
        window.title("💡 课程推荐")
        window.geometry("500x400")
        window.configure(bg=BG_COLOR)
        
        tk.Label(window, text="🎯 为您推荐以下课程", 
                font=("微软雅黑", 14, "bold"), bg=BG_COLOR).pack(pady=10)
        
        for i, course in enumerate(courses, 1):
            course_frame = tk.Frame(window, bg="#e3edfa", relief="ridge", bd=1)
            course_frame.pack(fill='x', padx=20, pady=5)
            
            tk.Label(course_frame, text=f"{i}. {course.name}", 
                    font=("微软雅黑", 12, "bold"), bg="#e3edfa").pack(anchor='w', padx=10, pady=5)
            
            tk.Label(course_frame, text=f"课程号: {course.course_id} | 学分: {course.credits}", 
                    font=("微软雅黑", 10), bg="#e3edfa", fg="gray").pack(anchor='w', padx=10)
            
            # 快速添加按钮
            create_button(course_frame, "添加到选课", 
                         lambda c=course: self.quick_add_course(c, window)).pack(anchor='e', padx=10, pady=5)
    
    def quick_add_course(self, course, window):
        """快速添加推荐课程"""
        course_info = {
            'id': course.course_id,
            'name': course.name,
            'credits': course.credits
        }
        
        # 检查重复
        for selected in self.selected_courses:
            if selected['id'] == course.course_id:
                messagebox.showwarning("提示", "该课程已在选课列表中！")
                return
        
        self.selected_courses.append(course_info)
        self.update_selected_display()
        messagebox.showinfo("成功", f"已添加课程：{course.name}")
        window.destroy()
    
    def confirm_selection(self):
        """确认选课"""
        if not self.selected_courses:
            messagebox.showwarning("提示", "请先选择课程！")
            return
        
        try:
            from sqlalchemy.orm import sessionmaker
            from models.models import Course
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            student_id = int(self.app.current_user)
            student_controller = StudentController(session)
            
            success_count = 0
            for course_info in self.selected_courses:
                # 根据course_id查找课程
                course = session.query(Course).filter_by(course_id=course_info['id']).first()
                if course:
                    try:
                        enrollment = student_controller.enroll_course(student_id, course.id)
                        if enrollment:
                            success_count += 1
                    except Exception as e:
                        print(f"选课失败: {course_info['name']} - {e}")
            
            session.close()
            
            if success_count > 0:
                messagebox.showinfo("选课成功", f"成功选择 {success_count} 门课程！")
                self.selected_courses.clear()
                self.update_selected_display()
                self.app.show_page(StudentMenuFrame)
            else:
                messagebox.showerror("选课失败", "所有课程选课失败，请检查是否重复选课！")
                
        except Exception as e:
            messagebox.showerror("错误", f"选课过程中发生错误: {e}")

# ========== 查看成绩 ==========
class ViewGradeFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=500, height=500)
        self.pack_propagate(False)
        inner = tk.Frame(self, bg=BG_COLOR)
        inner.pack(expand=True)
        tk.Label(inner, text="📈 查看成绩", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        inner.grid_columnconfigure(0, pad=16)
        inner.grid_columnconfigure(1, pad=16)
        tk.Label(inner, text="学号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_sid = tk.Entry(inner, font=DEFAULT_FONT, width=18, state='readonly')
        entry_sid.grid(row=1, column=1, sticky='w')
        entry_sid.insert(0, app.current_user)
        def submit():
            student_id = app.current_user
            db = get_db_session()
            student_controller = StudentController(db)
            info = student_controller.get_student_info(int(student_id))
            if info:
                stat = info['statistics']
                msg = f"姓名: {info['basic_info']['name']}\n学号: {info['basic_info']['student_id']}\nGPA: {stat['gpa']:.2f}"
                messagebox.showinfo("成绩信息", msg)
            else:
                messagebox.showerror("失败", "未找到学生信息")
            app.show_page(StudentMenuFrame)
        create_button(inner, "查询成绩", submit).grid(row=2, column=0, columnspan=2, pady=18)
        create_menu_button(inner, "返回", lambda: app.show_page(StudentMenuFrame)).grid(row=3, column=0, columnspan=2, pady=(0, 10))

# ========== 添加好友 ==========
class AddFriendFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # 创建主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 标题
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="🤝", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(title_frame, text="添加好友", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(10, 0))
        
        # 内容区域
        content_card, card_content = UIUtils.create_card(main_container)
        content_card.pack(fill='both', expand=True)
        
        # 表单区域
        form_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # 当前用户信息
        user_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        user_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(user_frame, text="👤 我的学号:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        user_id_var = tk.StringVar(value=app.current_user)
        tk.Label(user_frame, textvariable=user_id_var, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left', padx=(10, 0))
        
        # 好友ID输入
        friend_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        friend_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(friend_frame, text="👥 好友学号:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 好友ID输入框
        friend_container = tk.Frame(friend_frame, bg=ModernTheme.BG_CARD, 
                                   highlightbackground=ModernTheme.BORDER_COLOR, 
                                   highlightthickness=1, bd=0)
        friend_container.pack(side='left', padx=(10, 0), fill='x', expand=True)
        
        self.entry_friend = tk.Entry(friend_container, font=FontConfig.BODY_FONT,
                                    bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                    relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_friend.pack(fill='x', padx=10, pady=8, ipady=2)
        
        # 好友输入框焦点事件
        def friend_focus_in(event):
            friend_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                
        def friend_focus_out(event):
            friend_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
        
        self.entry_friend.bind("<FocusIn>", friend_focus_in)
        self.entry_friend.bind("<FocusOut>", friend_focus_out)
        
        # 提示信息
        hint_frame = tk.Frame(form_frame, bg=ModernTheme.BG_PRIMARY, bd=1, relief="solid")
        hint_frame.pack(fill='x', pady=(0, 20))
        
        hint_content = tk.Frame(hint_frame, bg=ModernTheme.BG_PRIMARY)
        hint_content.pack(fill='x', padx=15, pady=10)
        
        tk.Label(hint_content, text="💡", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.INFO_COLOR).pack(side='left')
        tk.Label(hint_content, text="请输入对方的13位学号", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(5, 0))
        
        # 好友列表区域
        friends_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        friends_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(friends_frame, text="🔍 我的好友", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w', pady=(0, 10))
        
        # 好友列表容器
        self.friends_list = tk.Frame(friends_frame, bg=ModernTheme.BG_CARD)
        self.friends_list.pack(fill='x')
        
        # 加载好友列表
        self.load_friends()
        
        # 按钮区域
        button_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', pady=(20, 0))
        
        # 添加好友按钮
        add_button = UIUtils.create_modern_button(
            button_frame, text="添加好友", icon="➕", 
            command=self.add_friend, style="primary"
        )
        add_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=lambda: app.show_page(StudentMenuFrame), style="secondary"
        )
        back_button.pack(side='left')
    
    def add_friend(self):
        """添加好友"""
        friend_id = self.entry_friend.get().strip()
        
        # 验证输入
        if not friend_id:
            messagebox.showerror("错误", "请输入好友学号")
            return
            
        if friend_id == self.app.current_user:
            messagebox.showerror("错误", "不能添加自己为好友")
            return
        
        # 添加好友
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            result = student_controller.add_friend(self.app.current_user, friend_id)
            
            if result["success"]:
                messagebox.showinfo("成功", "添加好友成功！")
                self.entry_friend.delete(0, tk.END)  # 清空输入框
                self.load_friends()  # 重新加载好友列表
            else:
                messagebox.showerror("失败", f"添加好友失败: {result['message']}")
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"添加好友时发生错误: {e}")
    
    def load_friends(self):
        """加载好友列表"""
        # 清空现有好友列表
        for widget in self.friends_list.winfo_children():
            widget.destroy()
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            friends = student_controller.get_friends(self.app.current_user)
            
            if not friends:
                # 显示无好友提示
                no_friends_frame = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                no_friends_frame.pack(fill='x', pady=10)
                
                tk.Label(no_friends_frame, text="😢 暂无好友", font=FontConfig.BODY_FONT,
                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack()
            else:
                # 显示好友列表
                for i, friend in enumerate(friends):
                    friend_item = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                    friend_item.pack(fill='x', pady=(0, 5))
                    
                    tk.Label(friend_item, text=f"👤 {friend['name']}", font=FontConfig.BODY_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
                    
                    tk.Label(friend_item, text=f"学号: {friend['student_id']}", font=FontConfig.BODY_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(10, 0))
                    
                    # 分割线
                    if i < len(friends) - 1:
                        separator = tk.Frame(self.friends_list, bg=ModernTheme.DIVIDER_COLOR, height=1)
                        separator.pack(fill='x', pady=5)
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"加载好友列表时发生错误: {e}")

# ========== 发送消息 ==========
class SendMessageFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # 创建主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 标题
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="✉️", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(title_frame, text="发送消息", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(10, 0))
        
        # 内容区域
        content_card, card_content = UIUtils.create_card(main_container)
        content_card.pack(fill='both', expand=True)
        
        # 表单区域
        form_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # 当前用户信息
        user_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        user_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(user_frame, text="👤 发送者:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        user_id_var = tk.StringVar(value=app.current_user)
        tk.Label(user_frame, textvariable=user_id_var, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left', padx=(10, 0))
        
        # 接收者ID输入
        receiver_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        receiver_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(receiver_frame, text="👥 接收者:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 接收者ID输入框
        receiver_container = tk.Frame(receiver_frame, bg=ModernTheme.BG_CARD, 
                                    highlightbackground=ModernTheme.BORDER_COLOR, 
                                    highlightthickness=1, bd=0)
        receiver_container.pack(side='left', padx=(10, 0), fill='x', expand=True)
        
        self.entry_receiver = tk.Entry(receiver_container, font=FontConfig.BODY_FONT,
                                     bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_MUTED,
                                     relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_receiver.pack(fill='x', padx=10, pady=8, ipady=2)
        self.entry_receiver.insert(0, "请输入接收者学号")
        
        # 接收者输入框焦点事件
        def receiver_focus_in(event):
            receiver_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
            if self.entry_receiver.get() == "请输入接收者学号":
                self.entry_receiver.delete(0, tk.END)
                self.entry_receiver.config(fg=ModernTheme.TEXT_PRIMARY)
                
        def receiver_focus_out(event):
            receiver_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            if not self.entry_receiver.get():
                self.entry_receiver.insert(0, "请输入接收者学号")
                self.entry_receiver.config(fg=ModernTheme.TEXT_MUTED)
        
        self.entry_receiver.bind("<FocusIn>", receiver_focus_in)
        self.entry_receiver.bind("<FocusOut>", receiver_focus_out)
        
        # 消息内容输入
        content_label_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        content_label_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(content_label_frame, text="📝 消息内容:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w')
        
        # 消息内容输入框
        content_container = tk.Frame(form_frame, bg=ModernTheme.BG_CARD, 
                                   highlightbackground=ModernTheme.BORDER_COLOR, 
                                   highlightthickness=1, bd=0)
        content_container.pack(fill='x', pady=(0, 20))
        
        self.text_content = tk.Text(content_container, font=FontConfig.BODY_FONT,
                                  bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_MUTED,
                                  relief="flat", bd=0, height=5, wrap='word',
                                  insertbackground=ModernTheme.SECONDARY_COLOR)
        self.text_content.pack(fill='both', padx=10, pady=10)
        self.text_content.insert('1.0', "请输入消息内容")
        
        # 消息内容焦点事件
        def content_focus_in(event):
            content_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
            if self.text_content.get('1.0', 'end-1c') == "请输入消息内容":
                self.text_content.delete('1.0', 'end')
                self.text_content.config(fg=ModernTheme.TEXT_PRIMARY)
                
        def content_focus_out(event):
            content_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            if not self.text_content.get('1.0', 'end-1c').strip():
                self.text_content.delete('1.0', 'end')
                self.text_content.insert('1.0', "请输入消息内容")
                self.text_content.config(fg=ModernTheme.TEXT_MUTED)
        
        self.text_content.bind("<FocusIn>", content_focus_in)
        self.text_content.bind("<FocusOut>", content_focus_out)
        
        # 好友选择区域
        friends_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        friends_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(friends_frame, text="👥 从好友中选择", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w', pady=(0, 10))
        
        # 好友列表容器框架
        friends_container = tk.Frame(friends_frame, bg=ModernTheme.BG_CARD)
        friends_container.pack(fill='x', pady=(0, 10))
        
        # 创建Canvas和Scrollbar
        friends_canvas = tk.Canvas(friends_container, bg=ModernTheme.BG_CARD, height=200, highlightthickness=0)
        friends_scrollbar = ttk.Scrollbar(friends_container, orient="vertical", command=friends_canvas.yview)
        
        # 好友列表容器
        self.friends_list = tk.Frame(friends_canvas, bg=ModernTheme.BG_CARD)
        
        # 配置滚动
        friends_canvas.configure(yscrollcommand=friends_scrollbar.set)
        friends_canvas.create_window((0, 0), window=self.friends_list, anchor="nw")
        
        # 布局
        friends_canvas.pack(side="left", fill="both", expand=True)
        friends_scrollbar.pack(side="right", fill="y")
        
        # 绑定滚动事件
        def configure_scroll_region(event):
            friends_canvas.configure(scrollregion=friends_canvas.bbox("all"))
        
        self.friends_list.bind('<Configure>', configure_scroll_region)
        
        # 鼠标滚轮事件
        def on_mousewheel(event):
            friends_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        friends_canvas.bind("<MouseWheel>", on_mousewheel)
        
        # 加载好友列表
        self.load_friends()
        
        # 按钮区域
        button_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', pady=(20, 0))
        
        # 发送消息按钮
        send_button = UIUtils.create_modern_button(
            button_frame, text="发送消息", icon="📤", 
            command=self.send_message, style="primary"
        )
        send_button.pack(side='left', padx=(0, 10))
        
        # 消息搜索按钮
        search_button = UIUtils.create_modern_button(
            button_frame, text="搜索消息", icon="🔍", 
            command=self.show_message_search, style="info"
        )
        search_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=lambda: app.show_page(StudentMenuFrame), style="secondary"
        )
        back_button.pack(side='left')
    
    def send_message(self):
        """发送消息"""
        receiver_id = self.entry_receiver.get().strip()
        content = self.text_content.get("1.0", tk.END).strip()
        
        # 验证输入
        if not receiver_id:
            messagebox.showerror("错误", "请输入接收者学号")
            return
            
        if receiver_id == self.app.current_user:
            messagebox.showerror("错误", "不能给自己发送消息")
            return
            
        if not content:
            messagebox.showerror("错误", "请输入消息内容")
            return
        
        # 发送消息
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            result = student_controller.send_message(self.app.current_user, receiver_id, content)
            
            if result["success"]:
                messagebox.showinfo("成功", "消息发送成功！")
                self.entry_receiver.delete(0, tk.END)  # 清空接收者输入框
                self.text_content.delete("1.0", tk.END)  # 清空消息内容
            else:
                messagebox.showerror("失败", f"消息发送失败: {result['message']}")
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"发送消息时发生错误: {e}")
    
    def load_friends(self):
        """加载好友列表"""
        # 清空现有好友列表
        for widget in self.friends_list.winfo_children():
            widget.destroy()
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            friends = student_controller.get_friends(self.app.current_user)
            
            if not friends:
                # 显示无好友提示
                no_friends_frame = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                no_friends_frame.pack(fill='x', pady=10)
                
                tk.Label(no_friends_frame, text="😢 暂无好友", font=FontConfig.BODY_FONT,
                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack()
            else:
                # 显示好友列表
                for i, friend in enumerate(friends):
                    friend_item = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                    friend_item.pack(fill='x', pady=(0, 5))
                    
                    friend_id = friend['student_id']
                    friend_name = friend['name']
                    
                    # 好友信息
                    info_frame = tk.Frame(friend_item, bg=ModernTheme.BG_CARD)
                    info_frame.pack(side='left')
                    
                    tk.Label(info_frame, text=f"👤 {friend_name}", font=FontConfig.BODY_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w')
                    
                    tk.Label(info_frame, text=f"学号: {friend_id}", font=FontConfig.CAPTION_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack(anchor='w')
                    
                    # 选择按钮
                    select_button = UIUtils.create_modern_button(
                        friend_item, text="选择", icon="✓", 
                        command=lambda fid=friend_id: self.select_friend(fid),
                        style="secondary"
                    )
                    select_button.pack(side='right')
                    
                    # 分割线
                    if i < len(friends) - 1:
                        separator = tk.Frame(self.friends_list, bg=ModernTheme.DIVIDER_COLOR, height=1)
                        separator.pack(fill='x', pady=5)
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"加载好友列表时发生错误: {e}")
    
    def select_friend(self, friend_id):
        """选择好友作为接收者"""
        self.entry_receiver.delete(0, tk.END)
        self.entry_receiver.insert(0, friend_id)
        self.entry_receiver.config(fg=ModernTheme.TEXT_PRIMARY)
    
    def show_message_search(self):
        """显示消息搜索窗口"""
        search_window = tk.Toplevel(self.app)
        search_window.title("🔍 消息全文搜索")
        search_window.geometry("600x500")
        search_window.transient(self.app)
        search_window.grab_set()
        
        # 窗口居中
        search_window.update_idletasks()
        width = search_window.winfo_width()
        height = search_window.winfo_height()
        x = (search_window.winfo_screenwidth() // 2) - (width // 2)
        y = (search_window.winfo_screenheight() // 2) - (height // 2)
        search_window.geometry(f"{width}x{height}+{x}+{y}")
        
        # 主容器
        main_frame = tk.Frame(search_window, bg=BG_COLOR)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # 标题
        title_label = tk.Label(main_frame, text="🔍 消息全文搜索", 
                             font=FontConfig.TITLE_FONT, bg=BG_COLOR, 
                             fg=ModernTheme.TEXT_PRIMARY)
        title_label.pack(pady=(0, 20))
        
        # 搜索框
        search_frame = tk.Frame(main_frame, bg=BG_COLOR)
        search_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(search_frame, text="搜索关键词:", font=FontConfig.BODY_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w')
        
        search_entry = tk.Entry(search_frame, font=FontConfig.BODY_FONT, width=50)
        search_entry.pack(fill='x', pady=(5, 0))
        
        # 搜索按钮
        button_frame = tk.Frame(main_frame, bg=BG_COLOR)
        button_frame.pack(fill='x', pady=(0, 15))
        
        def perform_search():
            query = search_entry.get().strip()
            if not query:
                messagebox.showwarning("提示", "请输入搜索关键词")
                return
            
            try:
                # 尝试导入并使用全文搜索功能
                try:
                    from data_import_optimizer import search_messages_api
                    results = search_messages_api(query, self.app.current_user, 20)
                except ImportError:
                    # 如果优化模块不可用，使用基本搜索
                    results = self.basic_message_search(query)
                
                # 清空结果区域
                for widget in results_frame.winfo_children():
                    widget.destroy()
                
                if results:
                    # 显示搜索结果
                    for i, result in enumerate(results[:10]):  # 最多显示10条
                        result_item = tk.Frame(results_frame, bg=ModernTheme.BG_CARD, 
                                             relief="solid", bd=1)
                        result_item.pack(fill='x', pady=(0, 5), padx=5)
                        
                        # 消息内容
                        content_text = result.get('content', '')[:100] + ('...' if len(result.get('content', '')) > 100 else '')
                        tk.Label(result_item, text=f"💬 {content_text}", 
                               font=FontConfig.BODY_FONT, bg=ModernTheme.BG_CARD, 
                               fg=ModernTheme.TEXT_PRIMARY, wraplength=500, justify='left').pack(anchor='w', padx=10, pady=5)
                        
                        # 发送者和时间信息
                        info_text = f"发送者: {result.get('sender', 'N/A')} | 时间: {result.get('time', 'N/A')}"
                        tk.Label(result_item, text=info_text, 
                               font=FontConfig.CAPTION_FONT, bg=ModernTheme.BG_CARD, 
                               fg=ModernTheme.TEXT_SECONDARY).pack(anchor='w', padx=10, pady=(0, 5))
                else:
                    # 无结果提示
                    no_result_label = tk.Label(results_frame, text="😔 未找到相关消息", 
                                             font=FontConfig.BODY_FONT, bg=BG_COLOR, 
                                             fg=ModernTheme.TEXT_SECONDARY)
                    no_result_label.pack(pady=20)
                    
            except Exception as e:
                messagebox.showerror("错误", f"搜索时发生错误: {e}")
        
        search_btn = UIUtils.create_modern_button(
            button_frame, text="搜索", icon="🔍", 
            command=perform_search, style="primary"
        )
        search_btn.pack(side='left')
        
        close_btn = UIUtils.create_modern_button(
            button_frame, text="关闭", icon="❌", 
            command=search_window.destroy, style="secondary"
        )
        close_btn.pack(side='left', padx=(10, 0))
        
        # 结果显示区域
        results_label = tk.Label(main_frame, text="搜索结果:", 
                               font=FontConfig.SUBTITLE_FONT, bg=BG_COLOR, 
                               fg=ModernTheme.TEXT_PRIMARY)
        results_label.pack(anchor='w')
        
        # 滚动结果区域
        canvas = tk.Canvas(main_frame, bg=BG_COLOR, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        results_frame = tk.Frame(canvas, bg=BG_COLOR)
        
        results_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=results_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 绑定回车键搜索
        search_entry.bind('<Return>', lambda e: perform_search())
        search_entry.focus()
    
    def basic_message_search(self, query):
        """基本的消息搜索功能（当优化模块不可用时）"""
        try:
            session = get_db_session()
            
            # 使用基本的LIKE查询搜索消息
            from sqlalchemy import text
            sql = text("""
                SELECT m.id, m.content, m.sender_id, m.receiver_id, m.send_time
                FROM message m
                WHERE (m.sender_id = :user_id OR m.receiver_id = :user_id)
                AND m.content LIKE :query
                ORDER BY m.send_time DESC
                LIMIT 20
            """)
            
            results = session.execute(sql, {
                'user_id': self.app.current_user,
                'query': f'%{query}%'
            }).fetchall()
            
            return [{'id': r.id, 'content': r.content, 'sender': r.sender_id, 
                    'receiver': r.receiver_id, 'time': r.send_time} for r in results]
        
        except Exception as e:
            print(f"基本搜索错误: {e}")
            return []
        finally:
            session.close()

# ========== 转账 ==========
class TransferFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # 转账警告系统：记录转账时间
        self.transfer_timestamps = []  # 存储最近的转账时间戳
        self.warning_threshold = 2  # 10秒内转账次数阈值
        self.warning_time_window = 10  # 时间窗口（秒）
        
        # 创建主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 标题
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="💸", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(title_frame, text="转账", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(10, 0))
        
        # 内容区域
        content_card, card_content = UIUtils.create_card(main_container)
        content_card.pack(fill='both', expand=True)
        
        # 表单区域
        form_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # 左侧表单和按钮区域
        left_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # 当前用户信息
        user_frame = tk.Frame(left_frame, bg=ModernTheme.BG_CARD)
        user_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(user_frame, text="👤 发送者:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        user_id_var = tk.StringVar(value=app.current_user)
        tk.Label(user_frame, textvariable=user_id_var, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR).pack(side='left', padx=(10, 0))
        
        # 接收者ID输入
        receiver_frame = tk.Frame(left_frame, bg=ModernTheme.BG_CARD)
        receiver_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(receiver_frame, text="👥 接收者:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 接收者ID输入框
        receiver_container = tk.Frame(receiver_frame, bg=ModernTheme.BG_CARD, 
                                    highlightbackground=ModernTheme.BORDER_COLOR, 
                                    highlightthickness=1, bd=0)
        receiver_container.pack(side='left', padx=(10, 0), fill='x', expand=True)
        
        self.entry_receiver = tk.Entry(receiver_container, font=FontConfig.BODY_FONT,
                                     bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                     relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_receiver.pack(fill='x', padx=10, pady=8, ipady=2)
        
        # 接收者输入框焦点事件
        def receiver_focus_in(event):
            receiver_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                
        def receiver_focus_out(event):
            receiver_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
        
        self.entry_receiver.bind("<FocusIn>", receiver_focus_in)
        self.entry_receiver.bind("<FocusOut>", receiver_focus_out)
        
        # 转账金额输入
        amount_frame = tk.Frame(left_frame, bg=ModernTheme.BG_CARD)
        amount_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(amount_frame, text="💰 金额:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 金额输入框
        amount_container = tk.Frame(amount_frame, bg=ModernTheme.BG_CARD, 
                                   highlightbackground=ModernTheme.BORDER_COLOR, 
                                   highlightthickness=1, bd=0)
        amount_container.pack(side='left', padx=(10, 0), fill='x', expand=True)
        
        self.entry_amount = tk.Entry(amount_container, font=FontConfig.BODY_FONT,
                                   bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                   relief="flat", bd=0, insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_amount.pack(fill='x', padx=10, pady=8, ipady=2)
        
        # 金额输入框焦点事件
        def amount_focus_in(event):
            amount_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                
        def amount_focus_out(event):
            amount_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
        
        self.entry_amount.bind("<FocusIn>", amount_focus_in)
        self.entry_amount.bind("<FocusOut>", amount_focus_out)
        
        # 提示信息
        hint_frame = tk.Frame(left_frame, bg=ModernTheme.BG_PRIMARY, bd=1, relief="solid")
        hint_frame.pack(fill='x', pady=(0, 20))
        
        hint_content = tk.Frame(hint_frame, bg=ModernTheme.BG_PRIMARY)
        hint_content.pack(fill='x', padx=15, pady=10)
        
        tk.Label(hint_content, text="💡", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.INFO_COLOR).pack(side='left')
        tk.Label(hint_content, text="请输入对方的13位学号和转账金额", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_SECONDARY).pack(side='left', padx=(5, 0))
        
        # 好友选择区域
        friends_frame = tk.Frame(left_frame, bg=ModernTheme.BG_CARD)
        friends_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(friends_frame, text="👥 从好友中选择", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w', pady=(0, 10))
        
        # 好友列表容器框架
        friends_container = tk.Frame(friends_frame, bg=ModernTheme.BG_CARD)
        friends_container.pack(fill='x', pady=(0, 10))
        
        # 创建Canvas和Scrollbar
        friends_canvas = tk.Canvas(friends_container, bg=ModernTheme.BG_CARD, height=200, highlightthickness=0)
        friends_scrollbar = ttk.Scrollbar(friends_container, orient="vertical", command=friends_canvas.yview)
        
        # 好友列表容器
        self.friends_list = tk.Frame(friends_canvas, bg=ModernTheme.BG_CARD)
        
        # 配置滚动
        friends_canvas.configure(yscrollcommand=friends_scrollbar.set)
        friends_canvas.create_window((0, 0), window=self.friends_list, anchor="nw")
        
        # 布局
        friends_canvas.pack(side="left", fill="both", expand=True)
        friends_scrollbar.pack(side="right", fill="y")
        
        # 绑定滚动事件
        def configure_scroll_region_transfer(event):
            friends_canvas.configure(scrollregion=friends_canvas.bbox("all"))
        
        self.friends_list.bind('<Configure>', configure_scroll_region_transfer)
        
        # 鼠标滚轮事件
        def on_mousewheel_transfer(event):
            friends_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        friends_canvas.bind("<MouseWheel>", on_mousewheel_transfer)
        
        # 加载好友列表
        self.load_friends()
        
        # 按钮区域
        button_frame = tk.Frame(left_frame, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', pady=(20, 0))
        
        # 转账按钮
        transfer_button = UIUtils.create_modern_button(
            button_frame, text="确认转账", icon="💸", 
            command=self.transfer_money, style="primary"
        )
        transfer_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=lambda: app.show_page(StudentMenuFrame), style="secondary"
        )
        back_button.pack(side='left')
        
        # 右侧转账记录区域
        right_frame = tk.Frame(form_frame, bg=ModernTheme.BG_CARD)
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        
        tk.Label(right_frame, text="📋 最近转账记录", font=FontConfig.SUBTITLE_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w', pady=(0, 10))
        
        # 创建滚动区域来容纳转账记录
        history_canvas = tk.Canvas(right_frame, bg=ModernTheme.BG_CARD, 
                                  highlightthickness=0, bd=0)
        history_canvas.pack(side='left', fill='both', expand=True)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(right_frame, orient="vertical", command=history_canvas.yview)
        scrollbar.pack(side='right', fill='y')
        
        # 配置画布
        history_canvas.configure(yscrollcommand=scrollbar.set)
        history_canvas.bind('<Configure>', lambda e: history_canvas.configure(scrollregion=history_canvas.bbox("all")))
        
        # 创建框架来放置转账记录
        self.transfer_history = tk.Frame(history_canvas, bg=ModernTheme.BG_CARD)
        history_canvas.create_window((0, 0), window=self.transfer_history, anchor='nw', width=history_canvas.winfo_reqwidth())
        
        # 加载转账记录
        self.load_transfer_history()
    
    def check_transfer_warning(self):
        """检查是否需要显示转账警告"""
        import time
        current_time = time.time()
        
        # 清理超过时间窗口的旧记录
        self.transfer_timestamps = [t for t in self.transfer_timestamps 
                                   if current_time - t <= self.warning_time_window]
        
        # 检查是否超过阈值
        return len(self.transfer_timestamps) >= self.warning_threshold
    
    def show_transfer_warning(self, receiver_id, amount):
        """显示转账警告弹窗"""
        warning_window = tk.Toplevel(self.app)
        warning_window.title("⚠️ 转账安全警告")
        warning_window.geometry("500x400")
        warning_window.transient(self.app)
        warning_window.grab_set()
        warning_window.configure(bg=ModernTheme.BG_PRIMARY)
        
        # 窗口居中
        warning_window.update_idletasks()
        width = warning_window.winfo_width()
        height = warning_window.winfo_height()
        x = (warning_window.winfo_screenwidth() // 2) - (width // 2)
        y = (warning_window.winfo_screenheight() // 2) - (height // 2)
        warning_window.geometry(f"{width}x{height}+{x}+{y}")
        
        # 主容器
        main_frame = tk.Frame(warning_window, bg=ModernTheme.BG_PRIMARY)
        main_frame.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 警告图标和标题
        title_frame = tk.Frame(main_frame, bg=ModernTheme.BG_PRIMARY)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="⚠️", font=("Arial", 48),
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.WARNING_COLOR).pack()
        
        tk.Label(title_frame, text="转账安全警告", font=FontConfig.TITLE_FONT,
                bg=ModernTheme.BG_PRIMARY, fg=ModernTheme.TEXT_PRIMARY).pack(pady=(10, 0))
        
        # 警告内容
        content_frame = tk.Frame(main_frame, bg=ModernTheme.BG_CARD, relief="solid", bd=1)
        content_frame.pack(fill='x', pady=(0, 20))
        
        content_inner = tk.Frame(content_frame, bg=ModernTheme.BG_CARD)
        content_inner.pack(fill='x', padx=20, pady=15)
        
        warning_text = f"""检测到您在{self.warning_time_window}秒内进行了多次转账操作！

当前转账信息：
• 接收者：{receiver_id}
• 金额：{amount} 元
• 近期转账次数：{len(self.transfer_timestamps) + 1}次

为了您的账户安全，请确认：
1. 确认接收者学号正确
2. 确认转账金额无误
3. 确认此次转账是您本人操作

如果发现异常，请立即停止转账并联系管理员。"""
        
        tk.Label(content_inner, text=warning_text, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                justify='left', wraplength=400).pack(anchor='w')
        
        # 按钮区域
        button_frame = tk.Frame(main_frame, bg=ModernTheme.BG_PRIMARY)
        button_frame.pack(fill='x', pady=(10, 0))
        
        result = {'continue': False}  # 用于存储用户选择
        
        def continue_transfer():
            result['continue'] = True
            warning_window.destroy()
        
        def cancel_transfer():
            result['continue'] = False
            warning_window.destroy()
        
        # 取消按钮
        cancel_button = UIUtils.create_modern_button(
            button_frame, text="取消转账", icon="❌", 
            command=cancel_transfer, style="danger"
        )
        cancel_button.pack(side='right', padx=(10, 0))
        
        # 继续按钮
        continue_button = UIUtils.create_modern_button(
            button_frame, text="确认继续", icon="✓", 
            command=continue_transfer, style="warning"
        )
        continue_button.pack(side='right')
        
        # 等待用户选择
        warning_window.wait_window()
        return result['continue']
    
    def record_transfer_time(self):
        """记录转账时间"""
        import time
        self.transfer_timestamps.append(time.time())
    
    def transfer_money(self):
        """转账"""
        receiver_id = self.entry_receiver.get().strip()
        amount_str = self.entry_amount.get().strip()
        
        # 验证输入
        if not receiver_id:
            messagebox.showerror("错误", "请输入接收者学号")
            return
            
        # 学号校验已删除，只检查是否为空
            
        if receiver_id == self.app.current_user:
            messagebox.showerror("错误", "不能给自己转账")
            return
            
        if not amount_str:
            messagebox.showerror("错误", "请输入转账金额")
            return
            
        try:
            amount = float(amount_str)
            if amount <= 0:
                messagebox.showerror("错误", "转账金额必须大于0")
                return
        except ValueError:
            messagebox.showerror("错误", "转账金额必须为数字")
            return
        
        # 检查转账警告
        if self.check_transfer_warning():
            # 显示警告弹窗，等待用户确认
            if not self.show_transfer_warning(receiver_id, amount):
                # 用户选择取消转账
                return
        
        # 执行转账
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            result = student_controller.transfer_money(self.app.current_user, receiver_id, amount)
            
            if result["success"]:
                # 记录转账时间
                self.record_transfer_time()
                messagebox.showinfo("成功", f"转账成功！金额: {amount} 元")
                self.entry_receiver.delete(0, tk.END)  # 清空接收者输入框
                self.entry_amount.delete(0, tk.END)  # 清空金额输入框
                self.load_transfer_history()  # 重新加载转账记录
            else:
                messagebox.showerror("失败", f"转账失败: {result['message']}")
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"转账时发生错误: {e}")
    
    def load_friends(self):
        """加载好友列表"""
        # 清空现有好友列表
        for widget in self.friends_list.winfo_children():
            widget.destroy()
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            friends = student_controller.get_friends(self.app.current_user)
            
            if not friends:
                # 显示无好友提示
                no_friends_frame = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                no_friends_frame.pack(fill='x', pady=10)
                
                tk.Label(no_friends_frame, text="😢 暂无好友", font=FontConfig.BODY_FONT,
                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack()
            else:
                # 显示好友列表
                for i, friend in enumerate(friends):
                    friend_item = tk.Frame(self.friends_list, bg=ModernTheme.BG_CARD)
                    friend_item.pack(fill='x', pady=(0, 5))
                    
                    friend_id = friend['student_id']
                    friend_name = friend['name']
                    
                    # 好友信息
                    info_frame = tk.Frame(friend_item, bg=ModernTheme.BG_CARD)
                    info_frame.pack(side='left')
                    
                    tk.Label(info_frame, text=f"👤 {friend_name}", font=FontConfig.BODY_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w')
                    
                    tk.Label(info_frame, text=f"学号: {friend_id}", font=FontConfig.CAPTION_FONT,
                            bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack(anchor='w')
                    
                    # 选择按钮
                    select_button = UIUtils.create_modern_button(
                        friend_item, text="选择", icon="✓", 
                        command=lambda fid=friend_id: self.select_friend(fid),
                        style="secondary"
                    )
                    select_button.pack(side='right')
                    
                    # 分割线
                    if i < len(friends) - 1:
                        separator = tk.Frame(self.friends_list, bg=ModernTheme.DIVIDER_COLOR, height=1)
                        separator.pack(fill='x', pady=5)
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"加载好友列表时发生错误: {e}")
    
    def select_friend(self, friend_id):
        """选择好友作为接收者"""
        self.entry_receiver.delete(0, tk.END)
        self.entry_receiver.insert(0, friend_id)
    
    def load_transfer_history(self):
        """加载转账记录"""
        # 清空现有转账记录
        for widget in self.transfer_history.winfo_children():
            widget.destroy()
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            transfers = student_controller.get_transfers(self.app.current_user)
            
            if not transfers:
                # 显示无转账记录提示
                no_transfers_frame = tk.Frame(self.transfer_history, bg=ModernTheme.BG_CARD)
                no_transfers_frame.pack(fill='x', pady=10)
                
                tk.Label(no_transfers_frame, text="📭 暂无转账记录", font=FontConfig.BODY_FONT,
                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY).pack()
            else:
                # 显示最近5条转账记录
                for i, transfer in enumerate(transfers[:5]):
                    transfer_item = tk.Frame(self.transfer_history, bg=ModernTheme.BG_CARD)
                    transfer_item.pack(fill='x', pady=(0, 10))
                    
                    # 转账类型标签
                    if transfer['type'] == 'sent':
                        type_label = UIUtils.create_badge(transfer_item, text="已转出", style="warning")
                        other_name = transfer.get('receiver_name', '未知')
                        other_id = transfer.get('receiver_id', '未知')
                        amount_text = f"-{transfer['amount']}"
                        amount_color = ModernTheme.ACCENT_COLOR
                    else:
                        type_label = UIUtils.create_badge(transfer_item, text="已收到", style="success")
                        other_name = transfer.get('sender_name', '未知')
                        other_id = transfer.get('sender_id', '未知')
                        amount_text = f"+{transfer['amount']}"
                        amount_color = ModernTheme.SUCCESS_COLOR
                    
                    type_label.pack(anchor='w')
                    
                    # 转账信息
                    info_frame = tk.Frame(transfer_item, bg=ModernTheme.BG_CARD)
                    info_frame.pack(fill='x', pady=(5, 0))
                    
                    tk.Label(info_frame, text=f"{'转给' if transfer['type'] == 'sent' else '来自'}: {other_name} ({other_id})",
                            font=FontConfig.CAPTION_FONT, bg=ModernTheme.BG_CARD,
                            fg=ModernTheme.TEXT_SECONDARY).pack(anchor='w')
                    
                    tk.Label(info_frame, text=f"时间: {transfer['time'].strftime('%Y-%m-%d %H:%M:%S')}",
                            font=FontConfig.CAPTION_FONT, bg=ModernTheme.BG_CARD,
                            fg=ModernTheme.TEXT_SECONDARY).pack(anchor='w')
                    
                    tk.Label(info_frame, text=f"金额: {amount_text} 元",
                            font=FontConfig.BODY_FONT, bg=ModernTheme.BG_CARD,
                            fg=amount_color).pack(anchor='w')
                    
                    # 再次转账按钮
                    if transfer['type'] == 'sent':
                        again_button = UIUtils.create_modern_button(
                            transfer_item, text="再次转账", icon="↩️", 
                            command=lambda fid=transfer.get('receiver_id', ''): self.select_friend(fid),
                            style="secondary"
                        )
                        again_button.pack(anchor='e', pady=(5, 0))
                    
                    # 分割线
                    if i < min(len(transfers), 5) - 1:
                        separator = tk.Frame(self.transfer_history, bg=ModernTheme.DIVIDER_COLOR, height=1)
                        separator.pack(fill='x', pady=5)
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"加载转账记录时发生错误: {e}")

# ========== 查看个人信息 ==========
class ViewInfoFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=500, height=500)
        self.pack_propagate(False)
        inner = tk.Frame(self, bg=BG_COLOR)
        inner.pack(expand=True)
        tk.Label(inner, text="👤 个人信息", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        inner.grid_columnconfigure(0, pad=16)
        inner.grid_columnconfigure(1, pad=16)
        tk.Label(inner, text="学号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_sid = tk.Entry(inner, font=DEFAULT_FONT, width=18, state='readonly')
        entry_sid.grid(row=1, column=1, sticky='w')
        entry_sid.insert(0, app.current_user)
        def submit():
            student_id = app.current_user
            db = get_db_session()
            student_controller = StudentController(db)
            info = student_controller.get_student_info(int(student_id))
            if info:
                stat = info['statistics']
                msg = (
                    f"姓名: {info['basic_info']['name']}\n"
                    f"学号: {info['basic_info']['student_id']}\n"
                    f"地址: {info['basic_info'].get('address', '')}\n"
                    f"余额: {info['basic_info'].get('balance', '')}\n"
                    f"GPA: {stat['gpa']:.2f}\n"
                    f"好友数: {stat['total_friends']}"
                )
                messagebox.showinfo("个人信息", msg)
            else:
                messagebox.showerror("失败", "未找到学生信息")
            app.show_page(StudentMenuFrame)
        create_button(inner, "查询信息", submit).grid(row=2, column=0, columnspan=2, pady=18)
        create_menu_button(inner, "返回", lambda: app.show_page(StudentMenuFrame)).grid(row=3, column=0, columnspan=2, pady=(0, 10))

# ========== 管理员相关Frame（以添加院系为例，其余同理迁移） ==========
class AddDepartmentFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        tk.Label(self, text="🏢 添加院系", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        self.grid_columnconfigure(0, pad=16)
        self.grid_columnconfigure(1, pad=16)
        tk.Label(self, text="院系编号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_deptid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_deptid.grid(row=1, column=1, sticky='w')
        add_hint(self, "请输入院系编号", 2, 1)
        tk.Label(self, text="院系名称:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=3, column=0, sticky='e')
        entry_name = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_name.grid(row=3, column=1, sticky='w')
        add_hint(self, "请输入院系名称", 4, 1)
        def submit():
            dept_id = entry_deptid.get()
            name = entry_name.get()
            db = get_db_session()
            admin_controller = AdminController(db)
            department = admin_controller.add_department(dept_id, name)
            messagebox.showinfo("成功", f"添加院系成功！院系ID: {department.id}")
            app.show_page(AdminMenuFrame)
        create_button(self, "提交添加", submit).grid(row=5, column=0, columnspan=2, pady=18)
        create_menu_button(self, "返回", lambda: app.show_page(AdminMenuFrame)).grid(row=6, column=0, columnspan=2, pady=(0, 10))

# ========== 添加课程 ==========
class AddCourseFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        tk.Label(self, text="➕ 添加课程", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        self.grid_columnconfigure(0, pad=16)
        self.grid_columnconfigure(1, pad=16)
        tk.Label(self, text="课程编号:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_cid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_cid.grid(row=1, column=1, sticky='w')
        add_hint(self, "请输入课程编号", 2, 1)
        tk.Label(self, text="课程名称:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=3, column=0, sticky='e')
        entry_name = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_name.grid(row=3, column=1, sticky='w')
        add_hint(self, "请输入课程名称", 4, 1)
        tk.Label(self, text="院系ID:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=5, column=0, sticky='e')
        entry_deptid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_deptid.grid(row=5, column=1, sticky='w')
        add_hint(self, "请输入院系ID", 6, 1)
        tk.Label(self, text="学分:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=7, column=0, sticky='e')
        entry_credits = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_credits.grid(row=7, column=1, sticky='w')
        add_hint(self, "请输入学分", 8, 1)
        def submit():
            try:
                department_id = int(entry_deptid.get())
                credits = float(entry_credits.get())
            except ValueError:
                messagebox.showerror("错误", "院系ID和学分必须为数字")
                return
            course_id = entry_cid.get()
            name = entry_name.get()
            db = get_db_session()
            admin_controller = AdminController(db)
            course = admin_controller.add_course(course_id, name, department_id, credits)
            messagebox.showinfo("成功", f"添加课程成功！课程ID: {course.id}")
            app.show_page(AdminMenuFrame)
        create_button(self, "提交添加", submit).grid(row=9, column=0, columnspan=2, pady=18)
        create_menu_button(self, "返回", lambda: app.show_page(AdminMenuFrame)).grid(row=10, column=0, columnspan=2, pady=(0, 10))

# ========== 更新课程 ==========
class UpdateCourseFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        tk.Label(self, text="🔄 更新课程", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        self.grid_columnconfigure(0, pad=16)
        self.grid_columnconfigure(1, pad=16)
        tk.Label(self, text="课程ID:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_cid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_cid.grid(row=1, column=1, sticky='w')
        add_hint(self, "请输入课程ID", 2, 1)
        tk.Label(self, text="新课程名称(可选):", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=3, column=0, sticky='e')
        entry_name = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_name.grid(row=3, column=1, sticky='w')
        add_hint(self, "可留空", 4, 1)
        tk.Label(self, text="新院系ID(可选):", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=5, column=0, sticky='e')
        entry_deptid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_deptid.grid(row=5, column=1, sticky='w')
        add_hint(self, "可留空", 6, 1)
        tk.Label(self, text="新学分(可选):", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=7, column=0, sticky='e')
        entry_credits = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_credits.grid(row=7, column=1, sticky='w')
        add_hint(self, "可留空", 8, 1)
        def submit():
            try:
                course_id = int(entry_cid.get())
            except ValueError:
                messagebox.showerror("错误", "课程ID必须为数字")
                return
            name = entry_name.get()
            department_id = entry_deptid.get()
            credits = entry_credits.get()
            db = get_db_session()
            admin_controller = AdminController(db)
            course = admin_controller.update_course(
                course_id,
                name if name else None,
                int(department_id) if department_id else None,
                float(credits) if credits else None
            )
            if course:
                messagebox.showinfo("成功", "更新课程成功！")
            else:
                messagebox.showerror("失败", "更新课程失败")
            app.show_page(AdminMenuFrame)
        create_button(self, "提交更新", submit).grid(row=9, column=0, columnspan=2, pady=18)
        create_menu_button(self, "返回", lambda: app.show_page(AdminMenuFrame)).grid(row=10, column=0, columnspan=2, pady=(0, 10))

# ========== 删除课程 ==========
class DeleteCourseFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        self.create_interface()
    
    def create_interface(self):
        """创建删除课程界面"""
        # 标题
        title_label = tk.Label(self, text="❌ 删除课程", 
                              font=FontConfig.TITLE_FONT, bg=BG_COLOR, fg=ModernTheme.ACCENT_COLOR)
        title_label.pack(pady=20)
        
        # 警告提示
        warning_card, warning_content = UIUtils.create_card(self, 
                                                           title="⚠️ 重要提示",
                                                           icon="⚠️")
        warning_card.pack(fill='x', padx=50, pady=20)
        
        warning_text = """删除课程是不可逆操作！
• 将删除课程的所有选课记录
• 将删除学生的相关成绩记录
• 请谨慎操作！"""
        
        tk.Label(warning_content, text=warning_text, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.ACCENT_COLOR,
                justify='left').pack(anchor='w')
        
        # 输入区域
        input_card, input_content = UIUtils.create_card(self,
                                                       title="🔍 选择要删除的课程",
                                                       icon="🔍")
        input_card.pack(fill='x', padx=50, pady=20)
        
        # 课程ID输入
        tk.Label(input_content, text="课程ID:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(anchor='w', pady=(0, 5))
        
        id_container, self.course_id_entry = UIUtils.create_modern_entry(input_content, "请输入课程ID")
        id_container.pack(fill='x', pady=(0, SizeConfig.PADDING_MEDIUM))
        
        # 查询按钮
        query_btn = UIUtils.create_modern_button(input_content, "查询课程", "🔍", self.query_course)
        query_btn.pack(pady=SizeConfig.PADDING_SMALL)
        
        # 课程信息显示区域
        self.info_frame = tk.Frame(self, bg=BG_COLOR)
        self.info_frame.pack(fill='x', padx=50, pady=20)
        
        # 操作按钮区域
        button_frame = tk.Frame(self, bg=BG_COLOR)
        button_frame.pack(pady=30)
        
        self.delete_btn = UIUtils.create_modern_button(button_frame, "确认删除", "❌", 
                                                      self.confirm_delete, style="danger")
        self.delete_btn.pack(side='left', padx=10)
        self.delete_btn.config(state='disabled')  # 初始禁用
        
        return_btn = UIUtils.create_modern_button(button_frame, "返回", "🏠", 
                                                 lambda: self.app.show_page(AdminMenuFrame))
        return_btn.pack(side='left', padx=10)
        
        # 当前课程信息
        self.current_course = None
    
    def query_course(self):
        """查询课程信息"""
        course_id = self.course_id_entry.get().strip()
        
        if not course_id or course_id == "请输入课程ID":
            messagebox.showerror("错误", "请输入课程ID")
            return
        
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 查询课程详细信息
            course_info = session.query(
                Course.id,
                Course.course_id,
                Course.name,
                Department.name.label('dept_name'),
                Course.credits,
                func.count(Enrollment.id).label('enrollment_count')
            ).join(Department)\
             .outerjoin(Enrollment)\
             .filter(Course.course_id == course_id)\
             .group_by(Course.id).first()
            
            session.close()
            
            if not course_info:
                messagebox.showerror("错误", "未找到该课程")
                self.clear_course_info()
                return
            
            # 显示课程信息
            self.show_course_info(course_info)
            self.current_course = course_info
            self.delete_btn.config(state='normal')
            
        except Exception as e:
            messagebox.showerror("错误", f"查询课程失败: {e}")
            self.clear_course_info()
    
    def show_course_info(self, course_info):
        """显示课程信息"""
        # 清空现有信息
        self.clear_course_info()
        
        # 创建课程信息卡片
        info_card, info_content = UIUtils.create_card(self.info_frame,
                                                     title=f"📚 {course_info.name}",
                                                     icon="📚")
        info_card.pack(fill='x')
        
        # 课程详细信息
        info_text = f"""
课程编号: {course_info.course_id}
课程名称: {course_info.name}
开课院系: {course_info.dept_name}
学分: {course_info.credits}
选课人数: {course_info.enrollment_count}人
        """
        
        tk.Label(info_content, text=info_text, font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                justify='left').pack(anchor='w')
        
        # 影响提示
        if course_info.enrollment_count > 0:
            impact_text = f"⚠️ 删除此课程将影响 {course_info.enrollment_count} 名学生的选课记录！"
            tk.Label(info_content, text=impact_text, font=FontConfig.BODY_FONT,
                    bg=ModernTheme.BG_CARD, fg=ModernTheme.ACCENT_COLOR,
                    justify='center').pack(pady=(10, 0))
    
    def clear_course_info(self):
        """清空课程信息显示"""
        for widget in self.info_frame.winfo_children():
            widget.destroy()
        self.current_course = None
        self.delete_btn.config(state='disabled')
    
    def confirm_delete(self):
        """确认删除课程"""
        if not self.current_course:
            messagebox.showerror("错误", "请先查询课程")
            return
        
        # 二次确认
        result = messagebox.askyesno(
            "确认删除", 
            f"确定要删除课程 '{self.current_course.name}' 吗？\n\n"
            f"此操作将：\n"
            f"• 删除课程本身\n"
            f"• 删除 {self.current_course.enrollment_count} 个选课记录\n"
            f"• 删除所有相关成绩记录\n\n"
            f"此操作不可撤销！",
            icon='warning'
        )
        
        if not result:
            return
        
        try:
            db = get_db_session()
            admin_controller = AdminController(db)
            
            # 执行删除
            success = admin_controller.delete_course(self.current_course.id)
            
            if success:
                messagebox.showinfo("成功", f"课程 '{self.current_course.name}' 删除成功！")
                self.clear_course_info()
                self.course_id_entry.delete(0, tk.END)
                self.course_id_entry.insert(0, "请输入课程ID")
                self.course_id_entry.config(fg=ModernTheme.TEXT_MUTED)
            else:
                messagebox.showerror("失败", "删除课程失败")
                
        except Exception as e:
            messagebox.showerror("错误", f"删除课程时发生错误: {e}")

# ========== 全部课程管理界面 ==========
class AllCoursesFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        self.create_interface()
        self.load_all_courses()
    
    def create_interface(self):
        """创建界面"""
        # 标题
        title_frame = tk.Frame(self, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=10)
        
        title_label = tk.Label(title_frame, text="📚 全部课程管理", 
                              font=FontConfig.TITLE_FONT, bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY)
        title_label.pack()
        
        # 搜索和筛选区域
        search_frame = tk.Frame(self, bg=ModernTheme.BG_CARD, relief="ridge", bd=1)
        search_frame.pack(fill='x', padx=SizeConfig.PADDING_MEDIUM, pady=(0, SizeConfig.PADDING_MEDIUM))
        
        # 搜索工具栏
        toolbar = tk.Frame(search_frame, bg=ModernTheme.BG_CARD)
        toolbar.pack(fill='x', padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_MEDIUM)
        
        # 搜索框
        tk.Label(toolbar, text="🔍 搜索:", font=FontConfig.BODY_FONT, 
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        search_container, self.search_entry = UIUtils.create_modern_entry(toolbar, "输入课程名称或课程号")
        search_container.pack(side='left', padx=(SizeConfig.PADDING_SMALL, SizeConfig.PADDING_MEDIUM), fill='x', expand=True)
        
        # 院系筛选
        tk.Label(toolbar, text="🏢 院系:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        self.dept_var = tk.StringVar(value="全部院系")
        self.dept_combo = ttk.Combobox(toolbar, textvariable=self.dept_var, 
                                      font=FontConfig.BODY_FONT, width=12, state='readonly')
        self.dept_combo.pack(side='left', padx=SizeConfig.PADDING_SMALL)
        
        # 搜索按钮
        search_btn = UIUtils.create_modern_button(toolbar, "搜索", "🔍", self.search_courses)
        search_btn.pack(side='left', padx=SizeConfig.PADDING_SMALL)
        
        refresh_btn = UIUtils.create_modern_button(toolbar, "刷新", "🔄", self.load_all_courses, style="secondary")
        refresh_btn.pack(side='left', padx=SizeConfig.PADDING_SMALL)
        
        # 课程列表区域
        list_frame = tk.Frame(self, bg=BG_COLOR)
        list_frame.pack(fill='both', expand=True, padx=SizeConfig.PADDING_MEDIUM)
        
        # 创建Treeview表格
        columns = ('课程号', '课程名称', '开课院系', '学分', '选课人数', '平均成绩', '操作')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=20)
        
        # 设置列标题和宽度
        self.tree.heading('课程号', text='课程号')
        self.tree.heading('课程名称', text='课程名称')
        self.tree.heading('开课院系', text='开课院系')
        self.tree.heading('学分', text='学分')
        self.tree.heading('选课人数', text='选课人数')
        self.tree.heading('平均成绩', text='平均成绩')
        self.tree.heading('操作', text='操作')
        
        self.tree.column('课程号', width=100)
        self.tree.column('课程名称', width=200)
        self.tree.column('开课院系', width=150)
        self.tree.column('学分', width=60)
        self.tree.column('选课人数', width=80)
        self.tree.column('平均成绩', width=80)
        self.tree.column('操作', width=120)
        
        # 滚动条
        v_scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(list_frame, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # 布局
        self.tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        # 双击事件
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # 底部按钮区域
        bottom_frame = tk.Frame(self, bg=BG_COLOR)
        bottom_frame.pack(fill='x', padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_MEDIUM)
        
        # 统计信息
        self.stats_label = tk.Label(bottom_frame, text="正在加载...", 
                                   font=FontConfig.BODY_FONT, bg=BG_COLOR, fg=ModernTheme.TEXT_SECONDARY)
        self.stats_label.pack(side='left')
        
        # 返回按钮
        return_btn = UIUtils.create_modern_button(bottom_frame, "返回", "🏠", 
                                                 lambda: self.app.show_page(AdminMenuFrame))
        return_btn.pack(side='right')
    
    def load_all_courses(self):
        """加载所有课程"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 获取所有院系用于筛选
            departments = session.query(Department.name).all()
            dept_names = ['全部院系'] + [dept[0] for dept in departments]
            self.dept_combo['values'] = dept_names
            
            # 获取课程数据
            courses_data = session.query(
                Course.course_id,
                Course.name,
                Department.name.label('dept_name'),
                Course.credits,
                func.count(Enrollment.id).label('enrollment_count'),
                func.avg(Enrollment.grade).label('avg_grade')
            ).join(Department)\
             .outerjoin(Enrollment)\
             .group_by(Course.id)\
             .order_by(Course.course_id).all()
            
            # 清空现有数据
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # 插入数据
            for course in courses_data:
                enrollment_count = course.enrollment_count or 0
                avg_grade = f"{course.avg_grade:.1f}" if course.avg_grade else "暂无"
                
                # 热度图标
                if enrollment_count >= 20:
                    heat_icon = "🔥🔥🔥"
                elif enrollment_count >= 10:
                    heat_icon = "🔥🔥"
                elif enrollment_count >= 5:
                    heat_icon = "🔥"
                else:
                    heat_icon = ""
                
                self.tree.insert('', 'end', values=(
                    course.course_id,
                    f"{course.name} {heat_icon}",
                    course.dept_name,
                    course.credits,
                    enrollment_count,
                    avg_grade,
                    "双击查看详情"
                ))
            
            # 更新统计信息
            total_courses = len(courses_data)
            total_enrollments = sum(course.enrollment_count or 0 for course in courses_data)
            avg_credits = sum(course.credits for course in courses_data) / total_courses if total_courses > 0 else 0
            
            self.stats_label.config(text=f"📊 共 {total_courses} 门课程 | 总选课人次: {total_enrollments} | 平均学分: {avg_credits:.1f}")
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"加载课程数据失败: {e}")
    
    def search_courses(self):
        """搜索课程"""
        search_text = self.search_entry.get()
        dept_filter = self.dept_var.get()
        
        # 如果是占位符文字，清空搜索
        if search_text == "输入课程名称或课程号":
            search_text = ""
        
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func, or_
            from models.models import Course, Department, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 构建查询
            query = session.query(
                Course.course_id,
                Course.name,
                Department.name.label('dept_name'),
                Course.credits,
                func.count(Enrollment.id).label('enrollment_count'),
                func.avg(Enrollment.grade).label('avg_grade')
            ).join(Department).outerjoin(Enrollment)
            
            # 搜索过滤
            if search_text:
                query = query.filter(or_(
                    Course.name.contains(search_text),
                    Course.course_id.contains(search_text)
                ))
            
            # 院系过滤
            if dept_filter != "全部院系":
                query = query.filter(Department.name == dept_filter)
            
            courses_data = query.group_by(Course.id).order_by(Course.course_id).all()
            
            # 清空现有数据
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # 插入搜索结果
            for course in courses_data:
                enrollment_count = course.enrollment_count or 0
                avg_grade = f"{course.avg_grade:.1f}" if course.avg_grade else "暂无"
                
                # 热度图标
                if enrollment_count >= 20:
                    heat_icon = "🔥🔥🔥"
                elif enrollment_count >= 10:
                    heat_icon = "🔥🔥"
                elif enrollment_count >= 5:
                    heat_icon = "🔥"
                else:
                    heat_icon = ""
                
                self.tree.insert('', 'end', values=(
                    course.course_id,
                    f"{course.name} {heat_icon}",
                    course.dept_name,
                    course.credits,
                    enrollment_count,
                    avg_grade,
                    "双击查看详情"
                ))
            
            # 更新搜索结果统计
            result_count = len(courses_data)
            self.stats_label.config(text=f"🔍 搜索结果: {result_count} 门课程")
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"搜索失败: {e}")
    
    def on_double_click(self, event):
        """双击查看课程详情"""
        item = self.tree.selection()[0] if self.tree.selection() else None
        if not item:
            return
        
        course_id = self.tree.item(item, 'values')[0]
        self.show_course_detail(course_id)
    
    def show_course_detail(self, course_id):
        """显示课程详细信息"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Enrollment, Student
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 获取课程基本信息
            course_info = session.query(
                Course.course_id,
                Course.name,
                Department.name.label('dept_name'),
                Course.credits
            ).join(Department).filter(Course.course_id == course_id).first()
            
            if not course_info:
                messagebox.showerror("错误", "课程不存在")
                return
            
            # 获取选课学生信息
            enrollments = session.query(
                Student.student_id,
                Student.name.label('student_name'),
                Enrollment.enrollment_date,
                Enrollment.grade
            ).join(Enrollment).join(Course)\
             .filter(Course.course_id == course_id).all()
            
            session.close()
            
            # 创建详情窗口
            detail_window = tk.Toplevel(self)
            detail_window.title(f"课程详情 - {course_info.name}")
            detail_window.geometry("700x500")
            detail_window.configure(bg=BG_COLOR)
            
            # 课程基本信息
            info_card, info_content = UIUtils.create_card(detail_window, 
                                                         title=f"📚 {course_info.name}",
                                                         icon="📖")
            info_card.pack(fill='x', padx=20, pady=10)
            
            info_text = f"""
课程编号: {course_info.course_id}
开课院系: {course_info.dept_name}
课程学分: {course_info.credits}
选课人数: {len(enrollments)}人
            """
            
            tk.Label(info_content, text=info_text, font=FontConfig.BODY_FONT,
                    bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                    justify='left').pack(anchor='w')
            
            # 选课学生列表
            if enrollments:
                students_card, students_content = UIUtils.create_card(detail_window,
                                                                    title="👥 选课学生名单",
                                                                    icon="👥")
                students_card.pack(fill='both', expand=True, padx=20, pady=10)
                
                # 创建学生列表表格
                columns = ('学号', '姓名', '选课日期', '成绩')
                student_tree = ttk.Treeview(students_content, columns=columns, show='headings', height=12)
                
                for col in columns:
                    student_tree.heading(col, text=col)
                    student_tree.column(col, width=150)
                
                # 添加滚动条
                student_scroll = ttk.Scrollbar(students_content, orient='vertical', command=student_tree.yview)
                student_tree.configure(yscrollcommand=student_scroll.set)
                
                student_tree.pack(side='left', fill='both', expand=True)
                student_scroll.pack(side='right', fill='y')
                
                # 插入学生数据
                for enrollment in enrollments:
                    grade_text = f"{enrollment.grade:.1f}" if enrollment.grade else "未评分"
                    student_tree.insert('', 'end', values=(
                        enrollment.student_id,
                        enrollment.student_name,
                        enrollment.enrollment_date.strftime('%Y-%m-%d') if enrollment.enrollment_date else "未知",
                        grade_text
                    ))
            
            # 关闭按钮
            close_btn = UIUtils.create_modern_button(detail_window, "关闭", "❌", detail_window.destroy)
            close_btn.pack(pady=20)
            
        except Exception as e:
            messagebox.showerror("错误", f"获取课程详情失败: {e}")

# ========== 增强版课程统计分析 ==========
class CourseStatsFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=900, height=700)
        self.pack_propagate(False)
        self.app = app
        self.create_enhanced_stats_interface()
        self.load_statistics()
    
    def create_enhanced_stats_interface(self):
        # 标题
        title_frame = tk.Frame(self, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=10)
        tk.Label(title_frame, text="📊 课程数据统计分析中心", 
                font=("微软雅黑", 20, "bold"), bg=BG_COLOR, fg="#2d3a4b").pack()
        
        # 主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=15, pady=10)
        
        # 上半部分：统计概览卡片
        overview_frame = tk.Frame(main_container, bg="#e3edfa", relief="ridge", bd=2)
        overview_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(overview_frame, text="📈 系统数据概览", font=("微软雅黑", 14, "bold"), 
                bg="#e3edfa", fg="#2d3a4b").pack(pady=10)
        
        # 创建统计卡片容器
        stats_container = tk.Frame(overview_frame, bg="#e3edfa")
        stats_container.pack(fill='x', padx=20, pady=10)
        
        # 配置网格权重
        for i in range(4):
            stats_container.grid_columnconfigure(i, weight=1)
        
        # 统计卡片
        self.total_courses_label = self.create_stat_card(stats_container, "📚 课程总数", "0", 0)
        self.total_depts_label = self.create_stat_card(stats_container, "🏢 院系总数", "0", 1)
        self.avg_credits_label = self.create_stat_card(stats_container, "⭐ 平均学分", "0.0", 2)
        self.total_enrollments_label = self.create_stat_card(stats_container, "👥 选课总数", "0", 3)
        
        # 中部：主要分析区域
        analysis_frame = tk.Frame(main_container, bg=BG_COLOR)
        analysis_frame.pack(fill='both', expand=True)
        
        # 左侧：院系课程分布
        left_frame = tk.Frame(analysis_frame, bg="#e3edfa", relief="ridge", bd=2)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="🏢 院系课程分布排行榜", 
                font=("微软雅黑", 12, "bold"), bg="#e3edfa").pack(pady=10)
        
        dept_text_frame = tk.Frame(left_frame)
        dept_text_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.dept_text = tk.Text(dept_text_frame, height=18, width=40, font=("微软雅黑", 9))
        dept_scroll = tk.Scrollbar(dept_text_frame, command=self.dept_text.yview)
        self.dept_text.config(yscrollcommand=dept_scroll.set)
        
        self.dept_text.pack(side='left', fill='both', expand=True)
        dept_scroll.pack(side='right', fill='y')
        
        # 右侧：热门课程排行
        right_frame = tk.Frame(analysis_frame, bg="#e3edfa", relief="ridge", bd=2)
        right_frame.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_frame, text="🔥 热门课程选课排行榜", 
                font=("微软雅黑", 12, "bold"), bg="#e3edfa").pack(pady=10)
        
        popular_text_frame = tk.Frame(right_frame)
        popular_text_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.popular_text = tk.Text(popular_text_frame, height=18, width=40, font=("微软雅黑", 9))
        popular_scroll = tk.Scrollbar(popular_text_frame, command=self.popular_text.yview)
        self.popular_text.config(yscrollcommand=popular_scroll.set)
        
        self.popular_text.pack(side='left', fill='both', expand=True)
        popular_scroll.pack(side='right', fill='y')
        
        # 底部按钮栏
        btn_frame = tk.Frame(self, bg=BG_COLOR)
        btn_frame.pack(fill='x', pady=15)
        
        # 左侧按钮组
        left_btn_frame = tk.Frame(btn_frame, bg=BG_COLOR)
        left_btn_frame.pack(side='left')
        
        create_button(left_btn_frame, "🔄 刷新数据", self.load_statistics).pack(side='left', padx=(20, 10))
        create_button(left_btn_frame, "📈 课程难度分析", self.show_difficulty_analysis).pack(side='left', padx=5)
        create_button(left_btn_frame, "📊 学科分布分析", self.show_subject_analysis).pack(side='left', padx=5)
        create_button(left_btn_frame, "🎯 个别课程统计", self.show_individual_course_stats).pack(side='left', padx=5)
        
        # 右侧返回按钮
        create_menu_button(btn_frame, "返回", lambda: self.app.show_page(AdminMenuFrame)).pack(side='right', padx=20)
    
    def create_stat_card(self, parent, title, value, column):
        """创建美观的统计卡片"""
        card_frame = tk.Frame(parent, bg="white", relief="ridge", bd=1, width=180, height=85)
        card_frame.grid(row=0, column=column, padx=10, pady=5, sticky='nsew')
        card_frame.pack_propagate(False)
        
        # 卡片内容
        tk.Label(card_frame, text=title, font=("微软雅黑", 10), 
                bg="white", fg="#666").pack(pady=(12, 2))
        value_label = tk.Label(card_frame, text=value, font=("微软雅黑", 18, "bold"), 
                              bg="white", fg="#2d3a4b")
        value_label.pack()
        
        return value_label
    
    def load_statistics(self):
        """加载完整的统计数据"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Department, Enrollment
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 基础统计数据
            total_courses = session.query(func.count(Course.id)).scalar() or 0
            total_depts = session.query(func.count(Department.id)).scalar() or 0
            avg_credits = session.query(func.avg(Course.credits)).scalar() or 0.0
            total_enrollments = session.query(func.count(Enrollment.id)).scalar() or 0
            
            # 更新统计卡片
            self.total_courses_label.config(text=str(total_courses))
            self.total_depts_label.config(text=str(total_depts))
            self.avg_credits_label.config(text=f"{avg_credits:.1f}")
            self.total_enrollments_label.config(text=str(total_enrollments))
            
            # 院系课程分布详细统计
            dept_stats = session.query(
                Department.name,
                func.count(Course.id).label('course_count'),
                func.avg(Course.credits).label('avg_credits'),
                func.sum(Course.credits).label('total_credits')
            ).join(Course)\
             .group_by(Department.id, Department.name)\
             .order_by(func.count(Course.id).desc()).all()
            
            # 更新院系分布显示
            self.dept_text.delete(1.0, tk.END)
            self.dept_text.insert(tk.END, "院系课程分布统计\n")
            self.dept_text.insert(tk.END, "=" * 45 + "\n\n")
            
            for i, (dept_name, count, avg_cred, total_cred) in enumerate(dept_stats[:20], 1):
                # 创建可视化条形图
                bar_length = min(int(count / 3), 25)
                bar = "█" * bar_length
                
                # 判断院系规模
                if count >= 20:
                    scale_icon = "🔥"
                elif count >= 10:
                    scale_icon = "⭐"
                else:
                    scale_icon = "💫"
                
                self.dept_text.insert(tk.END, f"{i:2d}. {scale_icon} {dept_name}\n")
                self.dept_text.insert(tk.END, f"    {bar} {count}门课程\n")
                self.dept_text.insert(tk.END, f"    📊 平均学分: {avg_cred:.1f} | 总学分: {total_cred:.1f}\n\n")
            
            # 热门课程统计
            popular_courses = session.query(
                Course.name,
                Course.course_id,
                Department.name.label('dept_name'),
                func.count(Enrollment.id).label('enrollment_count'),
                func.avg(Enrollment.grade).label('avg_grade')
            ).join(Department)\
             .outerjoin(Enrollment)\
             .group_by(Course.id)\
             .order_by(func.count(Enrollment.id).desc()).limit(20).all()
            
            # 更新热门课程显示
            self.popular_text.delete(1.0, tk.END)
            self.popular_text.insert(tk.END, "热门课程选课排行榜\n")
            self.popular_text.insert(tk.END, "=" * 45 + "\n\n")
            
            for i, course in enumerate(popular_courses, 1):
                enrollment_count = course.enrollment_count
                avg_grade = course.avg_grade or 0
                
                # 热度等级
                if enrollment_count >= 20:
                    heat_icons = "🔥🔥🔥"
                elif enrollment_count >= 10:
                    heat_icons = "🔥🔥"
                elif enrollment_count >= 5:
                    heat_icons = "🔥"
                else:
                    heat_icons = "⭐"
                
                # 难度等级
                if avg_grade >= 85:
                    difficulty = "😊简单"
                elif avg_grade >= 75:
                    difficulty = "😐中等"
                elif avg_grade >= 65:
                    difficulty = "😓较难"
                elif avg_grade > 0:
                    difficulty = "😰困难"
                else:
                    difficulty = "❓未知"
                
                self.popular_text.insert(tk.END, f"{i:2d}. {course.name}\n")
                self.popular_text.insert(tk.END, f"    🏢 {course.dept_name}\n")
                self.popular_text.insert(tk.END, f"    👥 选课: {enrollment_count}人 {heat_icons}\n")
                self.popular_text.insert(tk.END, f"    📝 难度: {difficulty} (平均分: {avg_grade:.1f})\n")
                self.popular_text.insert(tk.END, f"    🔢 课程号: {course.course_id}\n\n")
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"加载统计数据失败: {e}")
    
    def show_difficulty_analysis(self):
        """显示课程难度深度分析"""
        try:
            from sqlalchemy.orm import sessionmaker
            from sqlalchemy import func
            from models.models import Course, Enrollment, Department
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 获取课程难度数据
            difficulty_data = session.query(
                Course.name,
                Course.course_id,
                Department.name.label('dept_name'),
                func.avg(Enrollment.grade).label('avg_grade'),
                func.count(Enrollment.id).label('student_count'),
                func.min(Enrollment.grade).label('min_grade'),
                func.max(Enrollment.grade).label('max_grade')
            ).join(Department).join(Enrollment)\
             .filter(Enrollment.grade.isnot(None))\
             .group_by(Course.id)\
             .having(func.count(Enrollment.id) >= 3)\
             .order_by(func.avg(Enrollment.grade).asc()).all()
            
            session.close()
            
            if not difficulty_data:
                messagebox.showinfo("提示", "暂无足够的课程成绩数据进行难度分析\n(需要至少3个学生的成绩)")
                return
            
            # 创建难度分析窗口
            self.show_detailed_analysis_window("📈 课程难度深度分析", difficulty_data, "difficulty")
            
        except Exception as e:
            messagebox.showerror("错误", f"课程难度分析失败: {e}")
    
    def show_subject_analysis(self):
        """显示学科分布深度分析"""
        try:
            from sqlalchemy.orm import sessionmaker
            from models.models import Course
            
            Session = sessionmaker(bind=get_db_session().bind)
            session = Session()
            
            # 学科分类更精细化
            fields = {
                '💻 计算机科学': ['计算机', '软件', '人工智能', '数据', '算法', '编程', '系统', '网络'],
                '🔢 数学物理': ['数学', '统计', '概率', '物理', '力学', '光学', '量子', '几何'],
                '🧪 化学生物': ['化学', '分子', '有机', '无机', '生物', '细胞', '遗传', '生态'],
                '🏥 医学健康': ['医学', '临床', '病理', '药理', '护理', '健康', '解剖', '康复'],
                '⚙️ 工程技术': ['工程', '机械', '电气', '建筑', '材料', '制造', '设计', '自动化'],
                '💰 经济管理': ['经济', '金融', '管理', '商务', '会计', '市场', '营销', '投资'],
                '📚 语言文学': ['英语', '语言', '文学', '翻译', '外语', '汉语', '中文', '阿拉伯'],
                '🎨 艺术设计': ['美术', '音乐', '艺术', '设计', '绘画', '舞蹈', '戏剧', '摄影'],
                '⚖️ 法政社会': ['法学', '政治', '社会', '历史', '哲学', '心理', '教育', '新闻']
            }
            
            total_courses = session.query(func.count(Course.id)).scalar()
            field_stats = {}
            
            for field, keywords in fields.items():
                # 使用更精确的匹配方式
                course_ids = set()
                for keyword in keywords:
                    courses = session.query(Course.id).filter(Course.name.contains(keyword)).all()
                    course_ids.update([c[0] for c in courses])
                
                count = len(course_ids)
                field_stats[field] = {
                    'count': count,
                    'percentage': (count / total_courses * 100) if total_courses > 0 else 0,
                    'keywords': keywords
                }
            
            session.close()
            
            # 显示学科分析窗口
            self.show_subject_window(field_stats, total_courses)
            
        except Exception as e:
            messagebox.showerror("错误", f"学科分布分析失败: {e}")
    
    def show_individual_course_stats(self):
        """显示个别课程详细统计"""
        # 创建输入窗口
        input_window = tk.Toplevel(self)
        input_window.title("🎯 个别课程统计查询")
        input_window.geometry("400x200")
        input_window.configure(bg=BG_COLOR)
        
        tk.Label(input_window, text="请输入要查询的课程ID", 
                font=("微软雅黑", 14, "bold"), bg=BG_COLOR).pack(pady=20)
        
        entry_frame = tk.Frame(input_window, bg=BG_COLOR)
        entry_frame.pack(pady=10)
        
        tk.Label(entry_frame, text="课程ID:", font=("微软雅黑", 12), bg=BG_COLOR).pack(side='left')
        entry_cid = tk.Entry(entry_frame, font=("微软雅黑", 12), width=15)
        entry_cid.pack(side='left', padx=(10, 0))
        
        def query_course():
            try:
                course_id = int(entry_cid.get())
            except ValueError:
                messagebox.showerror("错误", "课程ID必须为数字")
                return
            
            # 查询课程详细统计
            db = get_db_session()
            admin_controller = AdminController(db)
            stats = admin_controller.get_course_statistics(course_id)
            
            if stats:
                input_window.destroy()
                self.show_course_detail_window(stats)
            else:
                messagebox.showerror("失败", "未找到课程信息")
        
        btn_frame = tk.Frame(input_window, bg=BG_COLOR)
        btn_frame.pack(pady=20)
        
        create_button(btn_frame, "查询", query_course).pack(side='left', padx=10)
        create_button(btn_frame, "取消", lambda: input_window.destroy()).pack(side='left', padx=10)
    
    def show_detailed_analysis_window(self, title, data, analysis_type):
        """显示详细分析窗口"""
        window = tk.Toplevel(self)
        window.title(title)
        window.geometry("800x600")
        window.configure(bg=BG_COLOR)
        
        tk.Label(window, text=title, 
                font=("微软雅黑", 16, "bold"), bg=BG_COLOR).pack(pady=10)
        
        # 创建表格
        from tkinter import ttk
        columns = ('排名', '课程名称', '院系', '平均分', '学生数', '最低分', '最高分', '难度等级')
        
        tree_frame = tk.Frame(window)
        tree_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=22)
        
        # 设置列标题和宽度
        tree.heading('排名', text='排名')
        tree.heading('课程名称', text='课程名称')
        tree.heading('院系', text='开课院系')
        tree.heading('平均分', text='平均分')
        tree.heading('学生数', text='学生数')
        tree.heading('最低分', text='最低分')
        tree.heading('最高分', text='最高分')
        tree.heading('难度等级', text='难度等级')
        
        tree.column('排名', width=50)
        tree.column('课程名称', width=180)
        tree.column('院系', width=120)
        tree.column('平均分', width=80)
        tree.column('学生数', width=80)
        tree.column('最低分', width=80)
        tree.column('最高分', width=80)
        tree.column('难度等级', width=100)
        
        # 滚动条
        scrollbar_v = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
        scrollbar_h = ttk.Scrollbar(tree_frame, orient='horizontal', command=tree.xview)
        tree.configure(yscrollcommand=scrollbar_v.set, xscrollcommand=scrollbar_h.set)
        
        tree.pack(side='left', fill='both', expand=True)
        scrollbar_v.pack(side='right', fill='y')
        scrollbar_h.pack(side='bottom', fill='x')
        
        # 填充数据
        for i, course in enumerate(data, 1):
            avg_grade = course.avg_grade or 0
            min_grade = course.min_grade or 0
            max_grade = course.max_grade or 0
            
            # 难度判定
            if avg_grade >= 85:
                difficulty = "😊 简单"
            elif avg_grade >= 75:
                difficulty = "😐 中等"
            elif avg_grade >= 65:
                difficulty = "😓 较难"
            else:
                difficulty = "😰 困难"
            
            tree.insert('', 'end', values=(
                i, course.name, course.dept_name, f"{avg_grade:.1f}", 
                course.student_count, f"{min_grade:.1f}", f"{max_grade:.1f}", difficulty
            ))
    
    def show_subject_window(self, field_stats, total_courses):
        """显示学科分布详细分析窗口"""
        window = tk.Toplevel(self)
        window.title("📊 学科分布深度分析")
        window.geometry("700x600")
        window.configure(bg=BG_COLOR)
        
        # 标题
        tk.Label(window, text="📊 各学科领域课程分布分析", 
                font=("微软雅黑", 16, "bold"), bg=BG_COLOR).pack(pady=10)
        
        # 总体信息
        info_frame = tk.Frame(window, bg="#e3edfa", relief="ridge", bd=2)
        info_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(info_frame, text=f"📈 课程总数: {total_courses}门 | 学科分类: {len(field_stats)}个领域", 
                font=("微软雅黑", 12, "bold"), bg="#e3edfa").pack(pady=8)
        
        # 分析图表
        chart_frame = tk.Frame(window, bg=BG_COLOR)
        chart_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        chart_text = tk.Text(chart_frame, font=("微软雅黑", 10), height=25)
        chart_scroll = tk.Scrollbar(chart_frame, command=chart_text.yview)
        chart_text.config(yscrollcommand=chart_scroll.set)
        
        chart_text.pack(side='left', fill='both', expand=True)
        chart_scroll.pack(side='right', fill='y')
        
        # 按课程数量排序
        sorted_fields = sorted(field_stats.items(), key=lambda x: x[1]['count'], reverse=True)
        
        chart_text.insert(tk.END, "学科领域课程分布详细分析\n")
        chart_text.insert(tk.END, "=" * 60 + "\n\n")
        
        for i, (field, stats) in enumerate(sorted_fields, 1):
            count = stats['count']
            percentage = stats['percentage']
            keywords = stats['keywords']
            
            # 创建可视化条形图
            bar_length = min(int(percentage / 2.5), 35)
            bar = "█" * bar_length
            
            # 规模评级
            if percentage >= 20:
                scale = "🔥 主导学科"
            elif percentage >= 10:
                scale = "⭐ 重点学科"
            elif percentage >= 5:
                scale = "💫 一般学科"
            else:
                scale = "🌟 特色学科"
            
            chart_text.insert(tk.END, f"{i:2d}. {field} ({scale})\n")
            chart_text.insert(tk.END, f"    {bar} {count}门课程 ({percentage:.1f}%)\n")
            chart_text.insert(tk.END, f"    🏷️ 关键词: {', '.join(keywords[:5])}\n\n")
        
        # 底部分析说明
        chart_text.insert(tk.END, "\n" + "=" * 60 + "\n")
        chart_text.insert(tk.END, "📋 分析说明:\n")
        chart_text.insert(tk.END, "• 统计基于课程名称关键词智能匹配\n")
        chart_text.insert(tk.END, "• 一门课程可能归属多个学科领域\n")
        chart_text.insert(tk.END, "• 数据反映学校学科建设重点方向\n")
    
    def show_course_detail_window(self, stats):
        """显示单个课程详细统计窗口"""
        window = tk.Toplevel(self)
        window.title(f"🎯 {stats['course_info']['name']} - 详细统计")
        window.geometry("500x400")
        window.configure(bg=BG_COLOR)
        
        # 课程基本信息
        info_frame = tk.Frame(window, bg="#e3edfa", relief="ridge", bd=2)
        info_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(info_frame, text=f"📚 {stats['course_info']['name']}", 
                font=("微软雅黑", 16, "bold"), bg="#e3edfa").pack(pady=5)
        
        tk.Label(info_frame, text=f"🏢 开课院系: {stats['course_info']['department']}", 
                font=("微软雅黑", 12), bg="#e3edfa").pack()
        
        # 统计数据
        stats_frame = tk.Frame(window, bg="#f8f9fa", relief="ridge", bd=2)
        stats_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        s = stats['statistics']
        
        stats_text = tk.Text(stats_frame, font=("微软雅黑", 11), height=15, bg="#f8f9fa")
        stats_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        stats_text.insert(tk.END, "📊 详细统计数据\n")
        stats_text.insert(tk.END, "=" * 40 + "\n\n")
        
        stats_text.insert(tk.END, f"👥 总学生数: {s['total_students']}人\n\n")
        stats_text.insert(tk.END, f"📈 平均成绩: {s['average_grade']:.2f}分\n\n")
        stats_text.insert(tk.END, f"✅ 通过率: {s['pass_rate']*100:.2f}%\n\n")
        
        # 成绩分析
        avg_grade = s['average_grade']
        if avg_grade >= 85:
            analysis = "😊 课程难度较低，学生掌握情况良好"
        elif avg_grade >= 75:
            analysis = "😐 课程难度适中，大部分学生能够掌握"
        elif avg_grade >= 65:
            analysis = "😓 课程具有一定挑战性，需要加强教学"
        else:
            analysis = "😰 课程难度较大，建议优化教学方法"
        
        stats_text.insert(tk.END, f"💡 课程分析: {analysis}\n\n")
        
        # 热度分析
        if s['total_students'] >= 20:
            popularity = "🔥 热门课程，选课人数众多"
        elif s['total_students'] >= 10:
            popularity = "⭐ 受欢迎课程，选课人数适中"
        elif s['total_students'] >= 5:
            popularity = "💫 一般课程，选课人数较少"
        else:
            popularity = "🌟 小众课程，选课人数很少"
        
        stats_text.insert(tk.END, f"🎯 课程热度: {popularity}\n")

# ========== 院系统计 ==========
class DeptStatsFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        tk.Label(self, text="🏫 院系统计", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").grid(row=0, column=0, columnspan=2, pady=(30, 10))
        self.grid_columnconfigure(0, pad=16)
        self.grid_columnconfigure(1, pad=16)
        tk.Label(self, text="院系ID:", font=DEFAULT_FONT, bg=BG_COLOR, anchor='e').grid(row=1, column=0, sticky='e')
        entry_deptid = tk.Entry(self, font=DEFAULT_FONT, width=18)
        entry_deptid.grid(row=1, column=1, sticky='w')
        add_hint(self, "请输入院系ID", 2, 1)
        def submit():
            try:
                dept_id = int(entry_deptid.get())
            except ValueError:
                messagebox.showerror("错误", "院系ID必须为数字")
                return
            db = get_db_session()
            admin_controller = AdminController(db)
            stats = admin_controller.get_department_statistics(dept_id)
            if stats:
                s = stats['statistics']
                msg = (
                    f"院系名称: {stats['department_info']['name']}\n"
                    f"总课程数: {s['total_courses']}\n"
                    f"总学生数: {s['total_students']}\n"
                    f"平均每门课程学生数: {s['average_students_per_course']:.2f}"
                )
                messagebox.showinfo("院系统计", msg)
            else:
                messagebox.showerror("失败", "未找到院系信息")
            app.show_page(AdminMenuFrame)
        create_button(self, "查询统计", submit).grid(row=3, column=0, columnspan=2, pady=18)
        create_menu_button(self, "返回", lambda: app.show_page(AdminMenuFrame)).grid(row=4, column=0, columnspan=2, pady=(0, 10))

# ========== 管理员注册学生账号Frame ==========
class AdminRegisterStudentFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=500, height=500)
        self.pack_propagate(False)
        inner = tk.Frame(self, bg=BG_COLOR)
        inner.pack(expand=True)
        tk.Label(inner, text="📝 学生注册账号", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").pack(pady=(20, 18))
        form = tk.Frame(inner, bg=BG_COLOR)
        form.pack()
        tk.Label(form, text="学号:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=0, column=0, sticky='e', pady=8)
        entry_id = tk.Entry(form, font=DEFAULT_FONT, width=22)
        entry_id.grid(row=0, column=1, pady=8)
        tk.Label(form, text="姓名:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=1, column=0, sticky='e', pady=8)
        entry_name = tk.Entry(form, font=DEFAULT_FONT, width=22)
        entry_name.grid(row=1, column=1, pady=8)
        tk.Label(form, text="初始密码:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=2, column=0, sticky='e', pady=8)
        entry_pwd = tk.Entry(form, font=DEFAULT_FONT, width=22)
        entry_pwd.grid(row=2, column=1, pady=8)
        entry_pwd.insert(0, "123456")
        def submit():
            sid = entry_id.get().strip()
            name = entry_name.get().strip()
            pwd = entry_pwd.get().strip()
            if not sid:
                messagebox.showerror("错误", "学号不能为空")
                return
            if not name:
                messagebox.showerror("错误", "姓名不能为空")
                return
            if not pwd:
                messagebox.showerror("错误", "密码不能为空")
                return
            if sid in USER_DB:
                messagebox.showerror("错误", "该学号已存在")
                return
            
            try:
                # 创建数据库中的Student记录
                db = get_db_session()
                student_controller = StudentController(db)
                import datetime
                birth_date = datetime.datetime.now() - datetime.timedelta(days=365*20)  # 默认20岁
                id_card = "ID" + sid + "0000"  # 简单构造一个ID卡号
                
                # 创建Student对象并设置余额
                student = student_controller.register_student(sid, name, birth_date, id_card, "默认地址")
                student.balance = 1000  # 设置默认余额
                db.commit()
                
                # 更新USER_DB用于登录
                USER_DB[sid] = {'password': pwd, 'type': 'student', 'name': name}
                
                messagebox.showinfo("成功", f"学生账号注册成功！学号: {sid}")
                app.show_page(AdminMenuFrame)
            except Exception as e:
                messagebox.showerror("错误", f"注册学生失败: {str(e)}")
        create_button(inner, "提交注册", submit).pack(pady=18)
        create_menu_button(inner, "返回", lambda: app.show_page(AdminMenuFrame)).pack()

# ========== 修改密码Frame ==========
class ChangePasswordFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR, width=500, height=500)
        self.pack_propagate(False)
        inner = tk.Frame(self, bg=BG_COLOR)
        inner.pack(expand=True)
        tk.Label(inner, text="🔑 修改密码", font=TITLE_FONT, bg=BG_COLOR, fg="#2d3a4b").pack(pady=(20, 18))
        form = tk.Frame(inner, bg=BG_COLOR)
        form.pack()
        tk.Label(form, text="原密码:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=0, column=0, sticky='e', pady=8)
        entry_old = tk.Entry(form, font=DEFAULT_FONT, width=22, show='*')
        entry_old.grid(row=0, column=1, pady=8)
        tk.Label(form, text="新密码:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=1, column=0, sticky='e', pady=8)
        entry_new = tk.Entry(form, font=DEFAULT_FONT, width=22, show='*')
        entry_new.grid(row=1, column=1, pady=8)
        tk.Label(form, text="确认新密码:", font=DEFAULT_FONT, bg=BG_COLOR).grid(row=2, column=0, sticky='e', pady=8)
        entry_new2 = tk.Entry(form, font=DEFAULT_FONT, width=22, show='*')
        entry_new2.grid(row=2, column=1, pady=8)
        def submit():
            old = entry_old.get().strip()
            new = entry_new.get().strip()
            new2 = entry_new2.get().strip()
            user = app.current_user
            if user not in USER_DB:
                messagebox.showerror("错误", "用户不存在")
                return
            if USER_DB[user]['password'] != old:
                messagebox.showerror("错误", "原密码错误")
                return
            if not new:
                messagebox.showerror("错误", "新密码不能为空")
                return
            if new != new2:
                messagebox.showerror("错误", "两次新密码不一致")
                return
            USER_DB[user]['password'] = new
            messagebox.showinfo("成功", "密码修改成功！")
            if app.user_type == 'admin':
                app.show_page(AdminMenuFrame)
            else:
                app.show_page(StudentMenuFrame)
        create_button(inner, "提交修改", submit).pack(pady=18)
        create_menu_button(inner, "返回", lambda: app.show_page(AdminMenuFrame if app.user_type=='admin' else StudentMenuFrame)).pack()

# ========== 登录校验用USER_DB ==========
# 修改LoginFrame的do_login方法，登录时用USER_DB校验
# ... 其他代码 ...

# ========== 消息记录查询 ==========
class MessageHistoryFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # 创建主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 标题
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="📋", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(title_frame, text="消息记录查询", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(10, 0))
        
        # 内容区域
        content_card, card_content = UIUtils.create_card(main_container)
        content_card.pack(fill='both', expand=True)
        
        # 搜索区域
        search_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        search_frame.pack(fill='x', padx=20, pady=20)
        
        # 搜索条件
        filter_frame = tk.Frame(search_frame, bg=ModernTheme.BG_CARD)
        filter_frame.pack(fill='x', pady=(0, 10))
        
        # 消息内容搜索（全文检索）
        content_search_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
        content_search_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(content_search_frame, text="🔍 消息内容:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 消息内容搜索框
        content_container = tk.Frame(content_search_frame, bg=ModernTheme.BG_CARD, 
                                   highlightbackground=ModernTheme.BORDER_COLOR, 
                                   highlightthickness=1, bd=0)
        content_container.pack(side='left', padx=(10, 0), fill='x', expand=True)
        
        self.entry_content = tk.Entry(content_container, font=FontConfig.BODY_FONT,
                                    bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                    relief="flat", bd=0,
                                    insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_content.pack(fill='x', padx=10, pady=8, ipady=2)
        
        # 消息内容搜索框焦点事件
        def content_focus_in(event):
            content_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                
        def content_focus_out(event):
            content_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
        
        self.entry_content.bind("<FocusIn>", content_focus_in)
        self.entry_content.bind("<FocusOut>", content_focus_out)
        self.entry_content.bind("<Return>", lambda e: self.search_messages())
        
        # 其他筛选条件
        other_filter_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
        other_filter_frame.pack(fill='x')
        
        # 学号输入框（管理员可查询任意学生，学生只能查自己）
        if self.app.user_type == "admin":
            student_frame = tk.Frame(other_filter_frame, bg=ModernTheme.BG_CARD)
            student_frame.pack(side='left', padx=(0, 20))
            
            tk.Label(student_frame, text="学号:", font=FontConfig.BODY_FONT,
                    bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
            
            # 学号输入框
            student_container = tk.Frame(student_frame, bg=ModernTheme.BG_CARD, 
                                       highlightbackground=ModernTheme.BORDER_COLOR, 
                                       highlightthickness=1, bd=0)
            student_container.pack(side='left', padx=(10, 0))
            
            self.entry_student = tk.Entry(student_container, font=FontConfig.BODY_FONT,
                                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                        relief="flat", bd=0, width=15,
                                        insertbackground=ModernTheme.SECONDARY_COLOR)
            self.entry_student.pack(fill='x', padx=10, pady=8, ipady=2)
            
            # 学号输入框焦点事件
            def student_focus_in(event):
                student_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                    
            def student_focus_out(event):
                student_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            
            self.entry_student.bind("<FocusIn>", student_focus_in)
            self.entry_student.bind("<FocusOut>", student_focus_out)
        
        # 消息类型选择
        type_frame = tk.Frame(other_filter_frame, bg=ModernTheme.BG_CARD)
        type_frame.pack(side='left', padx=(0, 20))
        
        tk.Label(type_frame, text="类型:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        self.type_var = tk.StringVar(value="全部")
        type_options = ["全部", "已发送", "已接收"]
        type_combo = ttk.Combobox(type_frame, textvariable=self.type_var, values=type_options, 
                                 width=8, font=FontConfig.BODY_FONT, state="readonly")
        type_combo.pack(side='left', padx=(10, 0))
        
        # 日期范围选择
        date_frame = tk.Frame(other_filter_frame, bg=ModernTheme.BG_CARD)
        date_frame.pack(side='left')
        
        tk.Label(date_frame, text="日期:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        self.date_var = tk.StringVar(value="全部")
        date_options = ["全部", "今天", "本周", "本月", "自定义"]
        date_combo = ttk.Combobox(date_frame, textvariable=self.date_var, values=date_options, 
                                 width=8, font=FontConfig.BODY_FONT, state="readonly")
        date_combo.pack(side='left', padx=(10, 0))
        
        # 搜索按钮
        button_frame = tk.Frame(search_frame, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', pady=(10, 0))
        
        search_button = UIUtils.create_modern_button(
            button_frame, text="查询", icon="🔍", 
            command=self.search_messages, style="primary"
        )
        search_button.pack(side='left', padx=(0, 10))
        
        # 全文搜索按钮
        fulltext_search_button = UIUtils.create_modern_button(
            button_frame, text="全文搜索", icon="🔎", 
            command=self.fulltext_search_messages, style="info"
        )
        fulltext_search_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=self.go_back, style="secondary"
        )
        back_button.pack(side='left')
        
        # 消息记录列表区域
        list_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        list_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # 创建表格
        columns = ('id', 'sender_id', 'sender_name', 'receiver_id', 'receiver_name', 'content', 'time')
        self.message_tree = ttk.Treeview(list_frame, columns=columns, show='headings', style="Modern.Treeview")
        
        # 定义列
        self.message_tree.heading('id', text='ID')
        self.message_tree.heading('sender_id', text='发送者学号')
        self.message_tree.heading('sender_name', text='发送者姓名')
        self.message_tree.heading('receiver_id', text='接收者学号')
        self.message_tree.heading('receiver_name', text='接收者姓名')
        self.message_tree.heading('content', text='消息内容')
        self.message_tree.heading('time', text='发送时间')
        
        # 设置列宽
        self.message_tree.column('id', width=50)
        self.message_tree.column('sender_id', width=100)
        self.message_tree.column('sender_name', width=100)
        self.message_tree.column('receiver_id', width=100)
        self.message_tree.column('receiver_name', width=100)
        self.message_tree.column('content', width=200)
        self.message_tree.column('time', width=150)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.message_tree.yview)
        self.message_tree.configure(yscrollcommand=scrollbar.set)
        
        # 放置表格和滚动条
        self.message_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # 加载消息记录
        self.search_messages()
    
    def fulltext_search_messages(self):
        """全文搜索消息记录"""
        # 获取搜索关键词
        query = self.entry_content.get().strip()
        if not query:
            messagebox.showwarning("提示", "请输入搜索关键词")
            return
        
        # 清空表格
        for item in self.message_tree.get_children():
            self.message_tree.delete(item)
        
        try:
            # 使用全文搜索API
            try:
                from data_import_optimizer import search_messages_api
                # 获取当前用户的数据库ID
                user_id = None
                if self.app.user_type != "admin":
                    session = get_db_session()
                    current_student = session.query(Student).filter_by(student_id=self.app.current_user).first()
                    if current_student:
                        user_id = current_student.id
                    session.close()
                
                results = search_messages_api(query, user_id=user_id, limit=100)
                
                # 显示搜索结果
                for result in results:
                    # 获取发送者和接收者的姓名
                    session = get_db_session()
                    try:
                        sender = session.query(Student).filter_by(id=result['sender']).first()
                        receiver = session.query(Student).filter_by(id=result['receiver']).first()
                        
                        sender_name = sender.name if sender else "未知"
                        receiver_name = receiver.name if receiver else "未知"
                        sender_id = sender.student_id if sender else "未知"
                        receiver_id = receiver.student_id if receiver else "未知"
                        
                        # 高亮显示搜索关键词
                        content = result['content']
                        if query.lower() in content.lower():
                            # 简单的高亮处理
                            content = content.replace(query, f"【{query}】")
                        
                        time_str = str(result['time'])[:19] if result['time'] else "未知时间"
                        
                        self.message_tree.insert('', 'end', values=(
                            result['id'], sender_id, sender_name, receiver_id, 
                            receiver_name, content, time_str
                        ), tags=('search_result',))
                        
                    finally:
                        session.close()
                
                # 设置搜索结果的特殊样式
                self.message_tree.tag_configure('search_result', background='#fff3cd')
                
                if results:
                    messagebox.showinfo("搜索完成", f"找到 {len(results)} 条相关消息")
                else:
                    messagebox.showinfo("搜索完成", "未找到相关消息")
                    
            except ImportError:
                # 如果全文搜索模块不可用，使用基本搜索
                messagebox.showwarning("提示", "全文搜索功能不可用，请先初始化全文搜索索引")
                
        except Exception as e:
            messagebox.showerror("错误", f"全文搜索时发生错误: {e}")
    
    def search_messages(self):
        """查询消息记录"""
        # 清空表格
        for item in self.message_tree.get_children():
            self.message_tree.delete(item)
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            # 获取查询参数
            student_id = self.app.current_user
            if self.app.user_type == "admin" and hasattr(self, 'entry_student'):
                student_id_input = self.entry_student.get().strip()
                if student_id_input:
                    student_id = student_id_input
            
            message_type = self.type_var.get()
            date_range = self.date_var.get()
            content_query = self.entry_content.get().strip()
            
            # 如果有内容搜索，使用基本的LIKE查询
            if content_query:
                from sqlalchemy import text, and_
                from models.models import Student, Message
                # 构建基本的内容搜索查询
                if self.app.user_type == "admin":
                    # 管理员查询
                    if student_id and student_id != self.app.current_user:
                        # 先根据学号获取数据库ID
                        target_student = session.query(Student).filter_by(student_id=student_id).first()
                        if target_student:
                            sql = text("""
                            SELECT m.id, m.sender_id, m.receiver_id, m.content, m.send_time,
                                   s1.student_id as sender_student_id, s1.name as sender_name,
                                   s2.student_id as receiver_student_id, s2.name as receiver_name
                            FROM message m
                            JOIN student s1 ON m.sender_id = s1.id
                            JOIN student s2 ON m.receiver_id = s2.id
                            WHERE (m.sender_id = :user_db_id OR m.receiver_id = :user_db_id)
                            AND m.content LIKE :query
                            ORDER BY m.send_time DESC
                            LIMIT 100
                            """)
                            results = session.execute(sql, {
                                'user_db_id': target_student.id,
                                'query': f'%{content_query}%'
                            }).fetchall()
                        else:
                            results = []
                    else:
                        sql = text("""
                        SELECT m.id, m.sender_id, m.receiver_id, m.content, m.send_time,
                               s1.student_id as sender_student_id, s1.name as sender_name,
                               s2.student_id as receiver_student_id, s2.name as receiver_name
                        FROM message m
                        JOIN student s1 ON m.sender_id = s1.id
                        JOIN student s2 ON m.receiver_id = s2.id
                        WHERE m.content LIKE :query
                        ORDER BY m.send_time DESC
                        LIMIT 100
                        """)
                        results = session.execute(sql, {'query': f'%{content_query}%'}).fetchall()
                else:
                    # 学生查询自己的消息 - 需要根据学号获取数据库ID
                    current_student = session.query(Student).filter_by(student_id=self.app.current_user).first()
                    if current_student:
                        sql = text("""
                        SELECT m.id, m.sender_id, m.receiver_id, m.content, m.send_time,
                               s1.student_id as sender_student_id, s1.name as sender_name,
                               s2.student_id as receiver_student_id, s2.name as receiver_name
                        FROM message m
                        JOIN student s1 ON m.sender_id = s1.id
                        JOIN student s2 ON m.receiver_id = s2.id
                        WHERE (m.sender_id = :user_db_id OR m.receiver_id = :user_db_id)
                        AND m.content LIKE :query
                        ORDER BY m.send_time DESC
                        LIMIT 100
                        """)
                        results = session.execute(sql, {
                            'user_db_id': current_student.id,
                            'query': f'%{content_query}%'
                        }).fetchall()
                    else:
                        results = []
                
                # 转换查询结果格式
                messages = []
                for r in results:
                    messages.append({
                        'id': r.id,
                        'sender_id': r.sender_student_id,
                        'sender_name': r.sender_name,
                        'receiver_id': r.receiver_student_id,
                        'receiver_name': r.receiver_name,
                        'content': r.content,
                        'time': r.send_time
                    })
            else:
                # 根据用户类型获取消息记录（原有逻辑）
                if self.app.user_type == "admin":
                    # 管理员可以查询所有消息
                    messages = student_controller.get_all_messages(
                        student_id=student_id if student_id != self.app.current_user else None,
                        message_type=None if message_type == "全部" else message_type,
                        date_range=None if date_range == "全部" else date_range
                    )
                else:
                    # 学生只能查询自己的消息
                    messages = student_controller.get_messages(
                        student_id,
                        message_type=None if message_type == "全部" else message_type,
                        date_range=None if date_range == "全部" else date_range
                    )
            
            # 显示消息记录
            for msg in messages:
                msg_id = msg.get('id', '')
                sender_id = msg.get('sender_id', '')
                sender_name = msg.get('sender_name', '')
                receiver_id = msg.get('receiver_id', '')
                receiver_name = msg.get('receiver_name', '')
                content = msg.get('content', '')
                msg_time = msg.get('time', datetime.now())
                if isinstance(msg_time, str):
                    time_str = msg_time
                else:
                    time_str = msg_time.strftime('%Y-%m-%d %H:%M:%S')
                
                # 如果有内容搜索，高亮显示关键词
                tags = ()
                if content_query and content_query.lower() in content.lower():
                    content = content.replace(content_query, f"【{content_query}】")
                    tags = ('search_highlight',)
                
                self.message_tree.insert('', 'end', values=(
                    msg_id, sender_id, sender_name, receiver_id, receiver_name, content, time_str
                ), tags=tags)
            
            # 设置搜索高亮样式
            if content_query:
                self.message_tree.tag_configure('search_highlight', background='#fff3cd')
                # 显示搜索结果统计
                if messages:
                    messagebox.showinfo("搜索完成", f"找到 {len(messages)} 条包含 '{content_query}' 的消息")
                else:
                    messagebox.showinfo("搜索完成", f"未找到包含 '{content_query}' 的消息")
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"查询消息记录时发生错误: {e}")
    
    def go_back(self):
        """返回上一页"""
        if self.app.user_type == "admin":
            self.app.show_page(AdminMenuFrame)
        else:
            self.app.show_page(StudentMenuFrame)

# ========== 转账记录查询 ==========
class TransferHistoryFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        
        # 创建主容器
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)
        
        # 标题
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="💰", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.SECONDARY_COLOR).pack(side='left')
        tk.Label(title_frame, text="转账记录查询", font=FontConfig.TITLE_FONT,
                bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY).pack(side='left', padx=(10, 0))
        
        # 内容区域
        content_card, card_content = UIUtils.create_card(main_container)
        content_card.pack(fill='both', expand=True)
        
        # 搜索区域
        search_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        search_frame.pack(fill='x', padx=20, pady=20)
        
        # 搜索条件
        filter_frame = tk.Frame(search_frame, bg=ModernTheme.BG_CARD)
        filter_frame.pack(fill='x', pady=(0, 10))
        
        # 学号输入框（管理员可查询任意学生，学生只能查自己）
        if self.app.user_type == "admin":
            student_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
            student_frame.pack(side='left', padx=(0, 20))
            
            tk.Label(student_frame, text="学号:", font=FontConfig.BODY_FONT,
                    bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
            
            # 学号输入框
            student_container = tk.Frame(student_frame, bg=ModernTheme.BG_CARD, 
                                       highlightbackground=ModernTheme.BORDER_COLOR, 
                                       highlightthickness=1, bd=0)
            student_container.pack(side='left', padx=(10, 0))
            
            self.entry_student = tk.Entry(student_container, font=FontConfig.BODY_FONT,
                                        bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                        relief="flat", bd=0, width=15,
                                        insertbackground=ModernTheme.SECONDARY_COLOR)
            self.entry_student.pack(fill='x', padx=10, pady=8, ipady=2)
            
            # 学号输入框焦点事件
            def student_focus_in(event):
                student_container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, highlightthickness=2)
                    
            def student_focus_out(event):
                student_container.config(highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
            
            self.entry_student.bind("<FocusIn>", student_focus_in)
            self.entry_student.bind("<FocusOut>", student_focus_out)
        
        # 转账类型选择
        type_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
        type_frame.pack(side='left', padx=(0, 20))
        
        tk.Label(type_frame, text="类型:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        self.type_var = tk.StringVar(value="全部")
        type_options = ["全部", "已转出", "已收到"]
        type_combo = ttk.Combobox(type_frame, textvariable=self.type_var, values=type_options, 
                                 width=8, font=FontConfig.BODY_FONT, state="readonly")
        type_combo.pack(side='left', padx=(10, 0))
        
        # 金额范围选择
        amount_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
        amount_frame.pack(side='left', padx=(0, 20))
        
        tk.Label(amount_frame, text="金额:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 最小金额
        min_container = tk.Frame(amount_frame, bg=ModernTheme.BG_CARD, 
                               highlightbackground=ModernTheme.BORDER_COLOR, 
                               highlightthickness=1, bd=0)
        min_container.pack(side='left', padx=(10, 5))
        
        self.entry_min = tk.Entry(min_container, font=FontConfig.BODY_FONT,
                                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                relief="flat", bd=0, width=6,
                                insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_min.pack(fill='x', padx=5, pady=8, ipady=2)
        
        tk.Label(amount_frame, text="至", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        # 最大金额
        max_container = tk.Frame(amount_frame, bg=ModernTheme.BG_CARD, 
                               highlightbackground=ModernTheme.BORDER_COLOR, 
                               highlightthickness=1, bd=0)
        max_container.pack(side='left', padx=(5, 0))
        
        self.entry_max = tk.Entry(max_container, font=FontConfig.BODY_FONT,
                                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY,
                                relief="flat", bd=0, width=6,
                                insertbackground=ModernTheme.SECONDARY_COLOR)
        self.entry_max.pack(fill='x', padx=5, pady=8, ipady=2)
        
        # 日期范围选择
        date_frame = tk.Frame(filter_frame, bg=ModernTheme.BG_CARD)
        date_frame.pack(side='left')
        
        tk.Label(date_frame, text="日期:", font=FontConfig.BODY_FONT,
                bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY).pack(side='left')
        
        self.date_var = tk.StringVar(value="全部")
        date_options = ["全部", "今天", "本周", "本月", "自定义"]
        date_combo = ttk.Combobox(date_frame, textvariable=self.date_var, values=date_options, 
                                 width=8, font=FontConfig.BODY_FONT, state="readonly")
        date_combo.pack(side='left', padx=(10, 0))
        
        # 搜索按钮
        button_frame = tk.Frame(search_frame, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', pady=(10, 0))
        
        search_button = UIUtils.create_modern_button(
            button_frame, text="查询", icon="🔍", 
            command=self.search_transfers, style="primary"
        )
        search_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=self.go_back, style="secondary"
        )
        back_button.pack(side='left')
        
        # 统计信息区域
        stats_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        stats_frame.pack(fill='x', padx=20, pady=(0, 10))
        
        # 统计信息标签
        self.stats_label = tk.Label(stats_frame, text="", font=FontConfig.BODY_FONT,
                                  bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY)
        self.stats_label.pack(anchor='w')
        
        # 转账记录列表区域
        list_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        list_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # 创建表格
        columns = ('id', 'sender_id', 'sender_name', 'receiver_id', 'receiver_name', 'amount', 'time')
        self.transfer_tree = ttk.Treeview(list_frame, columns=columns, show='headings', style="Modern.Treeview")
        
        # 定义列
        self.transfer_tree.heading('id', text='ID')
        self.transfer_tree.heading('sender_id', text='发送者学号')
        self.transfer_tree.heading('sender_name', text='发送者姓名')
        self.transfer_tree.heading('receiver_id', text='接收者学号')
        self.transfer_tree.heading('receiver_name', text='接收者姓名')
        self.transfer_tree.heading('amount', text='金额')
        self.transfer_tree.heading('time', text='转账时间')
        
        # 设置列宽
        self.transfer_tree.column('id', width=50)
        self.transfer_tree.column('sender_id', width=100)
        self.transfer_tree.column('sender_name', width=100)
        self.transfer_tree.column('receiver_id', width=100)
        self.transfer_tree.column('receiver_name', width=100)
        self.transfer_tree.column('amount', width=80)
        self.transfer_tree.column('time', width=150)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.transfer_tree.yview)
        self.transfer_tree.configure(yscrollcommand=scrollbar.set)
        
        # 放置表格和滚动条
        self.transfer_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # 加载转账记录
        self.search_transfers()
    
    def search_transfers(self):
        """查询转账记录"""
        # 清空表格
        for item in self.transfer_tree.get_children():
            self.transfer_tree.delete(item)
        
        try:
            session = get_db_session()
            student_controller = StudentController(session)
            
            # 获取查询参数
            student_id = self.app.current_user
            if self.app.user_type == "admin" and hasattr(self, 'entry_student'):
                student_id_input = self.entry_student.get().strip()
                if student_id_input:
                    student_id = student_id_input
            
            transfer_type = self.type_var.get()
            date_range = self.date_var.get()
            
            # 金额范围
            min_amount = None
            max_amount = None
            try:
                if self.entry_min.get().strip():
                    min_amount = float(self.entry_min.get().strip())
                if self.entry_max.get().strip():
                    max_amount = float(self.entry_max.get().strip())
            except ValueError:
                messagebox.showwarning("警告", "金额必须为数字")
            
            # 根据用户类型获取转账记录
            if self.app.user_type == "admin":
                # 管理员可以查询所有转账
                transfers = student_controller.get_all_transfers(
                    student_id=student_id if student_id != self.app.current_user else None,
                    transfer_type=None if transfer_type == "全部" else transfer_type,
                    min_amount=min_amount,
                    max_amount=max_amount,
                    date_range=None if date_range == "全部" else date_range
                )
            else:
                # 学生只能查询自己的转账
                transfers = student_controller.get_transfers(
                    student_id,
                    transfer_type=None if transfer_type == "全部" else transfer_type,
                    min_amount=min_amount,
                    max_amount=max_amount,
                    date_range=None if date_range == "全部" else date_range
                )
            
            # 显示转账记录
            total_sent = 0
            total_received = 0
            
            for transfer in transfers:
                transfer_id = transfer.get('id', '')
                sender_id = transfer.get('sender_id', '')
                sender_name = transfer.get('sender_name', '')
                receiver_id = transfer.get('receiver_id', '')
                receiver_name = transfer.get('receiver_name', '')
                amount = transfer.get('amount', 0)
                time_str = transfer.get('time', datetime.now()).strftime('%Y-%m-%d %H:%M:%S')
                
                # 计算统计信息
                if transfer.get('type') == 'sent':
                    total_sent += amount
                    # 设置转出记录的颜色为红色
                    self.transfer_tree.insert('', 'end', values=(
                        transfer_id, sender_id, sender_name, receiver_id, receiver_name, f"-{amount}", time_str
                    ), tags=('sent',))
                else:
                    total_received += amount
                    # 设置收到记录的颜色为绿色
                    self.transfer_tree.insert('', 'end', values=(
                        transfer_id, sender_id, sender_name, receiver_id, receiver_name, f"+{amount}", time_str
                    ), tags=('received',))
            
            # 设置标签颜色
            self.transfer_tree.tag_configure('sent', foreground=ModernTheme.ACCENT_COLOR)
            self.transfer_tree.tag_configure('received', foreground=ModernTheme.SUCCESS_COLOR)
            
            # 更新统计信息
            stats_text = f"共 {len(transfers)} 条记录 | 转出: {total_sent:.2f} 元 | 收到: {total_received:.2f} 元 | 净收入: {total_received - total_sent:.2f} 元"
            self.stats_label.config(text=stats_text)
            
            session.close()
        except Exception as e:
            messagebox.showerror("错误", f"查询转账记录时发生错误: {e}")
    
    def go_back(self):
        """返回上一页"""
        if self.app.user_type == "admin":
            self.app.show_page(AdminMenuFrame)
        else:
            self.app.show_page(StudentMenuFrame)

# ========== 查看所有学生Frame ==========
class ViewAllStudentsFrame(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG_COLOR)
        self.app = app
        self.create_interface()
    
    def create_interface(self):
        """创建查看所有学生的界面"""
        # 主标题
        title_frame = tk.Frame(self, bg=BG_COLOR)
        title_frame.pack(fill='x', pady=(20, 10))
        
        title_label = tk.Label(title_frame, text="👥 学生管理", 
                              font=("微软雅黑", 24, "bold"),
                              bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY)
        title_label.pack()
        
        # 主容器卡片
        card, card_content = UIUtils.create_card(
            self, title="注册学生列表", icon="📝", 
            width=1000, height=600
        )
        card.pack(fill='both', expand=True, padx=20, pady=20)
        
        # 搜索和筛选区域
        search_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        search_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        # 搜索输入框
        search_label = tk.Label(search_frame, text="🔍 搜索学生:", 
                               font=FontConfig.BODY_FONT,
                               bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY)
        search_label.pack(side='left')
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                               font=FontConfig.BODY_FONT, width=25,
                               bg="white", fg=ModernTheme.TEXT_PRIMARY,
                               relief="solid", bd=1)
        search_entry.pack(side='left', padx=(10, 0), pady=2)
        search_entry.bind('<KeyRelease>', self.on_search)
        
        # 搜索按钮
        search_button = UIUtils.create_modern_button(
            search_frame, text="查询", icon="🔍", 
            command=self.search_students, style="primary"
        )
        search_button.pack(side='left', padx=(10, 0))
        
        # 刷新按钮
        refresh_button = UIUtils.create_modern_button(
            search_frame, text="刷新", icon="🔄", 
            command=self.load_students, style="secondary"
        )
        refresh_button.pack(side='left', padx=(10, 0))
        
        # 统计信息区域
        stats_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        stats_frame.pack(fill='x', padx=20, pady=(0, 10))
        
        self.stats_label = tk.Label(stats_frame, text="", font=FontConfig.BODY_FONT,
                                  bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY)
        self.stats_label.pack(anchor='w')
        
        # 学生列表区域
        list_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        list_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # 创建表格
        columns = ('id', 'student_id', 'name', 'birth_date', 'id_card', 'balance', 'friends_count', 'courses_count')
        self.student_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # 定义列标题
        self.student_tree.heading('id', text='数据库ID')
        self.student_tree.heading('student_id', text='学号')
        self.student_tree.heading('name', text='姓名')
        self.student_tree.heading('birth_date', text='出生日期')
        self.student_tree.heading('id_card', text='身份证号')
        self.student_tree.heading('balance', text='余额(元)')
        self.student_tree.heading('friends_count', text='好友数')
        self.student_tree.heading('courses_count', text='选课数')
        
        # 设置列宽
        self.student_tree.column('id', width=60)
        self.student_tree.column('student_id', width=120)
        self.student_tree.column('name', width=100)
        self.student_tree.column('birth_date', width=100)
        self.student_tree.column('id_card', width=150)
        self.student_tree.column('balance', width=80)
        self.student_tree.column('friends_count', width=80)
        self.student_tree.column('courses_count', width=80)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.student_tree.yview)
        self.student_tree.configure(yscrollcommand=scrollbar.set)
        
        # 放置表格和滚动条
        self.student_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # 绑定双击事件
        self.student_tree.bind('<Double-1>', self.on_student_double_click)
        
        # 操作按钮区域
        button_frame = tk.Frame(card_content, bg=ModernTheme.BG_CARD)
        button_frame.pack(fill='x', padx=20, pady=(10, 0))
        
        # 查看详情按钮
        detail_button = UIUtils.create_modern_button(
            button_frame, text="查看详情", icon="👁", 
            command=self.view_student_detail, style="primary"
        )
        detail_button.pack(side='left', padx=(0, 10))
        
        # 重置余额按钮
        reset_balance_button = UIUtils.create_modern_button(
            button_frame, text="重置余额", icon="💰", 
            command=self.reset_student_balance, style="warning"
        )
        reset_balance_button.pack(side='left', padx=(0, 10))
        
        # 返回按钮
        back_button = UIUtils.create_modern_button(
            button_frame, text="返回", icon="⬅️", 
            command=self.go_back, style="secondary"
        )
        back_button.pack(side='right')
        
        # 加载学生数据
        self.load_students()
    
    def load_students(self):
        """加载所有学生数据"""
        try:
            session = get_db_session()
            from models.models import Student, Enrollment
            from sqlalchemy import func, distinct, text
            
            # 简化查询，分别获取统计信息
            # 首先获取基本学生信息
            students = session.query(Student).all()
            
            # 清空表格
            for item in self.student_tree.get_children():
                self.student_tree.delete(item)
            
            # 填充数据
            total_students = 0
            total_balance = 0
            total_friends = 0
            total_courses = 0
            
            for student in students:
                # 获取好友数量（使用原始SQL查询）
                friends_count_result = session.execute(text("""
                    SELECT COUNT(*) FROM friendship 
                    WHERE student_id1 = :student_id OR student_id2 = :student_id
                """), {'student_id': student.id}).scalar()
                friends_count = friends_count_result or 0
                
                # 获取选课数量
                courses_count = session.query(func.count(Enrollment.id)).filter(
                    Enrollment.student_id == student.id
                ).scalar() or 0
                
                # 插入学生数据
                self.student_tree.insert('', 'end', values=(
                    student.id,
                    student.student_id,
                    student.name,
                    student.birth_date.strftime('%Y-%m-%d') if student.birth_date else '',
                    student.id_card or '',
                    f"{student.balance:.2f}" if student.balance else "0.00",
                    friends_count,
                    courses_count
                ))
                
                # 统计数据
                total_students += 1
                total_balance += (student.balance or 0)
                total_friends += friends_count
                total_courses += courses_count
            
            # 更新统计信息
            avg_balance = total_balance / total_students if total_students > 0 else 0
            avg_friends = total_friends / total_students if total_students > 0 else 0
            avg_courses = total_courses / total_students if total_students > 0 else 0
            
            stats_text = (f"共 {total_students} 名学生 | "
                         f"总余额: {total_balance:.2f} 元 (平均: {avg_balance:.2f} 元) | "
                         f"总好友关系: {total_friends//2} 对 (平均每人: {avg_friends:.1f} 个) | "
                         f"总选课: {total_courses} 门 (平均每人: {avg_courses:.1f} 门)")
            self.stats_label.config(text=stats_text)
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"加载学生数据时发生错误: {e}")
    
    def on_search(self, event=None):
        """实时搜索"""
        search_term = self.search_var.get().strip()
        if len(search_term) >= 2:  # 至少输入2个字符才开始搜索
            self.search_students()
        elif len(search_term) == 0:  # 清空搜索框时显示所有学生
            self.load_students()
    
    def search_students(self):
        """搜索学生"""
        search_term = self.search_var.get().strip()
        if not search_term:
            self.load_students()
            return
        
        try:
            session = get_db_session()
            from models.models import Student, Enrollment
            from sqlalchemy import func, or_, text
            
            # 查询匹配的学生
            students = session.query(Student).filter(
                or_(
                    Student.student_id.like(f'%{search_term}%'),
                    Student.name.like(f'%{search_term}%'),
                    Student.id_card.like(f'%{search_term}%')
                )
            ).all()
            
            # 清空表格
            for item in self.student_tree.get_children():
                self.student_tree.delete(item)
            
            # 填充搜索结果
            found_count = 0
            for student in students:
                # 获取好友数量（使用原始SQL查询）
                friends_count_result = session.execute(text("""
                    SELECT COUNT(*) FROM friendship 
                    WHERE student_id1 = :student_id OR student_id2 = :student_id
                """), {'student_id': student.id}).scalar()
                friends_count = friends_count_result or 0
                
                # 获取选课数量
                courses_count = session.query(func.count(Enrollment.id)).filter(
                    Enrollment.student_id == student.id
                ).scalar() or 0
                
                # 插入学生数据
                self.student_tree.insert('', 'end', values=(
                    student.id,
                    student.student_id,
                    student.name,
                    student.birth_date.strftime('%Y-%m-%d') if student.birth_date else '',
                    student.id_card or '',
                    f"{student.balance:.2f}" if student.balance else "0.00",
                    friends_count,
                    courses_count
                ))
                found_count += 1
            
            # 更新统计信息
            self.stats_label.config(text=f"搜索到 {found_count} 名学生 (关键词: {search_term})")
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"搜索学生时发生错误: {e}")
    
    def on_student_double_click(self, event):
        """双击学生行查看详情"""
        self.view_student_detail()
    
    def view_student_detail(self):
        """查看学生详情"""
        selection = self.student_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请选择一个学生")
            return
        
        item = self.student_tree.item(selection[0])
        student_data = item['values']
        
        if not student_data:
            return
        
        # 创建详情窗口
        detail_window = tk.Toplevel(self)
        detail_window.title("学生详情")
        detail_window.geometry("600x500")
        detail_window.configure(bg=BG_COLOR)
        detail_window.resizable(False, False)
        
        # 居中显示
        detail_window.transient(self)
        detail_window.grab_set()
        
        # 标题
        title_label = tk.Label(detail_window, text="📋 学生详细信息", 
                              font=("微软雅黑", 18, "bold"),
                              bg=BG_COLOR, fg=ModernTheme.TEXT_PRIMARY)
        title_label.pack(pady=(20, 30))
        
        # 创建信息框架
        info_frame = tk.Frame(detail_window, bg="white", relief="solid", bd=1)
        info_frame.pack(fill='both', expand=True, padx=30, pady=(0, 30))
        
        # 学生基本信息
        info_data = [
            ("数据库ID:", student_data[0]),
            ("学号:", student_data[1]),
            ("姓名:", student_data[2]),
            ("出生日期:", student_data[3]),
            ("身份证号:", student_data[4]),
            ("账户余额:", f"{student_data[5]} 元"),
            ("好友数量:", f"{student_data[6]} 人"),
            ("选课数量:", f"{student_data[7]} 门")
        ]
        
        for i, (label, value) in enumerate(info_data):
            row = i // 2
            col = (i % 2) * 3
            
            # 标签
            label_widget = tk.Label(info_frame, text=label, 
                                   font=("微软雅黑", 12, "bold"),
                                   bg="white", fg=ModernTheme.TEXT_PRIMARY,
                                   anchor='e')
            label_widget.grid(row=row, column=col, sticky='e', padx=(20, 5), pady=15)
            
            # 值
            value_widget = tk.Label(info_frame, text=value, 
                                   font=("微软雅黑", 12),
                                   bg="white", fg=ModernTheme.TEXT_SECONDARY,
                                   anchor='w')
            value_widget.grid(row=row, column=col+1, sticky='w', padx=(5, 20), pady=15)
        
        # 按钮框架
        button_frame = tk.Frame(detail_window, bg=BG_COLOR)
        button_frame.pack(pady=20)
        
        # 关闭按钮
        close_button = UIUtils.create_modern_button(
            button_frame, text="关闭", icon="❌", 
            command=detail_window.destroy, style="secondary"
        )
        close_button.pack()
    
    def reset_student_balance(self):
        """重置学生余额"""
        selection = self.student_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请选择一个学生")
            return
        
        item = self.student_tree.item(selection[0])
        student_data = item['values']
        student_name = student_data[2]
        
        # 确认对话框
        result = messagebox.askyesno("确认重置", 
                                   f"确定要将学生 {student_name} 的余额重置为 1000 元吗？")
        if not result:
            return
        
        try:
            session = get_db_session()
            from models.models import Student
            
            student_id = student_data[0]  # 数据库ID
            student = session.query(Student).filter(Student.id == student_id).first()
            
            if student:
                student.balance = 1000.0
                session.commit()
                messagebox.showinfo("成功", f"已将学生 {student_name} 的余额重置为 1000 元")
                self.load_students()  # 刷新列表
            else:
                messagebox.showerror("错误", "找不到该学生")
            
            session.close()
            
        except Exception as e:
            messagebox.showerror("错误", f"重置余额时发生错误: {e}")
    
    def go_back(self):
        """返回管理员菜单"""
        self.app.show_page(AdminMenuFrame)

if __name__ == "__main__":
    init_db()
    
    # 注册测试学生账号
    from register_test_students import register_test_students
    register_test_students()
    
    # 设置所有学生的余额为10000元
    from update_student_balance import update_student_balance
    update_student_balance()
    
    app = MainApp()
    app.mainloop()