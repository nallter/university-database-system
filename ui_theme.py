#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI主题配置文件
定义现代化的界面设计主题和样式
"""

import tkinter as tk
from tkinter import ttk

# ========== 颜色主题配置 ==========
class ModernTheme:
    """现代化UI主题"""
    
    # 主色调
    PRIMARY_COLOR = "#2c3e50"      # 深蓝灰色
    SECONDARY_COLOR = "#3498db"    # 天蓝色
    ACCENT_COLOR = "#e74c3c"       # 红色强调
    SUCCESS_COLOR = "#27ae60"      # 绿色
    WARNING_COLOR = "#f39c12"      # 橙色
    INFO_COLOR = "#9b59b6"         # 紫色
    
    # 背景色
    BG_PRIMARY = "#ecf0f1"         # 主背景 - 浅灰
    BG_SECONDARY = "#bdc3c7"       # 次要背景 - 中灰
    BG_CARD = "#ffffff"            # 卡片背景 - 白色
    BG_SIDEBAR = "#34495e"         # 侧边栏背景 - 深灰蓝
    BG_HEADER = "#2c3e50"          # 标题栏背景
    
    # 文字颜色
    TEXT_PRIMARY = "#2c3e50"       # 主要文字
    TEXT_SECONDARY = "#7f8c8d"     # 次要文字
    TEXT_MUTED = "#95a5a6"         # 弱化文字
    TEXT_WHITE = "#ffffff"         # 白色文字
    TEXT_LINK = "#3498db"          # 链接文字
    
    # 边框和分割线
    BORDER_COLOR = "#bdc3c7"       # 边框颜色
    DIVIDER_COLOR = "#ecf0f1"      # 分割线颜色
    
    # 状态颜色
    HOVER_COLOR = "#3498db"        # 悬停颜色
    ACTIVE_COLOR = "#2980b9"       # 激活颜色
    DISABLED_COLOR = "#95a5a6"     # 禁用颜色
    
    # 阴影效果
    SHADOW_LIGHT = "#ecf0f1"
    SHADOW_DARK = "#bdc3c7"

# ========== 字体配置 ==========
class FontConfig:
    """字体配置"""
    
    # 字体族
    FONT_FAMILY = "微软雅黑"
    FONT_FAMILY_EN = "Segoe UI"
    FONT_FAMILY_MONO = "Consolas"
    
    # 字体大小
    SIZE_HUGE = 24
    SIZE_XLARGE = 20
    SIZE_LARGE = 16
    SIZE_MEDIUM = 12
    SIZE_SMALL = 10
    SIZE_TINY = 8
    
    # 预定义字体
    TITLE_FONT = (FONT_FAMILY, SIZE_XLARGE, "bold")
    SUBTITLE_FONT = (FONT_FAMILY, SIZE_LARGE, "bold")
    HEADER_FONT = (FONT_FAMILY, SIZE_MEDIUM, "bold")
    BODY_FONT = (FONT_FAMILY, SIZE_MEDIUM)
    CAPTION_FONT = (FONT_FAMILY, SIZE_SMALL)
    BUTTON_FONT = (FONT_FAMILY, SIZE_MEDIUM, "bold")

# ========== 间距和尺寸配置 ==========
class SizeConfig:
    """尺寸配置"""
    
    # 间距
    PADDING_TINY = 4
    PADDING_SMALL = 8
    PADDING_MEDIUM = 12
    PADDING_LARGE = 16
    PADDING_XLARGE = 20
    PADDING_HUGE = 24
    
    # 边距
    MARGIN_SMALL = 5
    MARGIN_MEDIUM = 10
    MARGIN_LARGE = 15
    MARGIN_XLARGE = 20
    
    # 圆角
    RADIUS_SMALL = 4
    RADIUS_MEDIUM = 8
    RADIUS_LARGE = 12
    
    # 按钮尺寸
    BUTTON_HEIGHT = 35
    BUTTON_WIDTH_SMALL = 80
    BUTTON_WIDTH_MEDIUM = 120
    BUTTON_WIDTH_LARGE = 160
    
    # 输入框尺寸
    ENTRY_HEIGHT = 35
    ENTRY_WIDTH_SMALL = 100
    ENTRY_WIDTH_MEDIUM = 150
    ENTRY_WIDTH_LARGE = 200
    
    # 卡片阴影
    SHADOW_OFFSET = 2
    SHADOW_BLUR = 4

# ========== 图标配置 ==========
class IconConfig:
    """图标配置"""
    
    # Emoji图标
    ICONS = {
        'home': '🏠',
        'user': '👤', 
        'users': '👥',
        'book': '📚',
        'course': '📖',
        'grade': '📈',
        'friend': '🤝',
        'message': '✉️',
        'money': '💸',
        'transfer': '💰',
        'setting': '⚙️',
        'logout': '🚪',
        'add': '➕',
        'edit': '✏️',
        'delete': '❌',
        'search': '🔍',
        'filter': '🎯',
        'stats': '📊',
        'chart': '📈',
        'report': '📋',
        'success': '✅',
        'warning': '⚠️',
        'error': '❌',
        'info': 'ℹ️',
        'star': '⭐',
        'fire': '🔥',
        'heart': '❤️',
        'like': '👍',
        'dislike': '👎',
        'department': '🏢',
        'teacher': '👨‍🏫',
        'student': '🎓',
        'admin': '👨‍💼',
        'calendar': '📅',
        'clock': '🕐',
        'email': '📧',
        'phone': '📱',
        'location': '📍',
        'graduation': '🎓',
        'certificate': '📜',
        'trophy': '🏆',
        'medal': '🥇',
        'refresh': '🔄',
        'sync': '🔄',
        'upload': '📤',
        'download': '📥',
        'print': '🖨️',
        'save': '💾',
        'folder': '📁',
        'file': '📄',
        'image': '🖼️',
        'video': '🎥',
        'audio': '🎵',
        'lock': '🔒',
        'unlock': '🔓',
        'eye': '👁️',
        'hide': '🙈',
        'history': '📋',
        'notification': '🔔',
        'time': '⏰',
        'wallet': '👛',
        'bank': '🏦',
        'credit_card': '💳',
        'payment': '💲',
        'transaction': '💱',
        'shopping': '🛒',
        'gift': '🎁',
        'analysis': '📊',
        'dashboard': '📊',
        'document': '📄',
        'cloud': '☁️',
        'database': '🗄️',
        'security': '🔐',
        'settings': '⚙️',
        'tools': '🛠️',
        'support': '🛟',
        'help': '❓',
        'idea': '💡',
        'chat': '💬',
        'comment': '💬',
        'group': '👥',
        'team': '👥',
        'person': '👤',
        'profile': '👤'
    }

# ========== 动画配置 ==========
class AnimationConfig:
    """动画配置"""
    
    # 动画时长（毫秒）
    DURATION_FAST = 150
    DURATION_NORMAL = 300
    DURATION_SLOW = 500
    
    # 缓动函数
    EASE_IN = "ease-in"
    EASE_OUT = "ease-out"
    EASE_IN_OUT = "ease-in-out"

# ========== 现代化UI工具函数 ==========
class UIUtils:
    """UI工具函数"""
    
    @staticmethod
    def create_gradient_frame(parent, color1, color2, width=200, height=100):
        """创建渐变背景框架"""
        frame = tk.Frame(parent, width=width, height=height)
        frame.pack_propagate(False)
        
        # 简单的渐变效果模拟
        canvas = tk.Canvas(frame, width=width, height=height, highlightthickness=0)
        canvas.pack(fill='both', expand=True)
        
        # 创建渐变条带
        steps = 50
        for i in range(steps):
            y = i * height // steps
            ratio = i / steps
            # 简单的颜色插值
            r1, g1, b1 = UIUtils.hex_to_rgb(color1)
            r2, g2, b2 = UIUtils.hex_to_rgb(color2)
            
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            
            color = f"#{r:02x}{g:02x}{b:02x}"
            canvas.create_rectangle(0, y, width, y + height//steps + 1, 
                                  fill=color, outline=color)
        
        return frame, canvas
    
    @staticmethod
    def hex_to_rgb(hex_color):
        """将十六进制颜色转换为RGB"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    @staticmethod
    def create_card(parent, title="", content="", icon="", **kwargs):
        """创建现代化卡片"""
        # 移除固定尺寸参数，改为自适应
        card_kwargs = {k: v for k, v in kwargs.items() if k not in ['width', 'height']}
        
        # 主卡片框架 - 简化设计，避免复杂的place布局
        card = tk.Frame(parent, bg=ModernTheme.BG_CARD, 
                       relief="solid", bd=1, **card_kwargs)
        
        # 卡片内容容器
        content_frame = tk.Frame(card, bg=ModernTheme.BG_CARD)
        content_frame.pack(fill='both', expand=True, padx=SizeConfig.PADDING_XLARGE, 
                          pady=SizeConfig.PADDING_LARGE)
        
        # 标题区域
        if title or icon:
            title_frame = tk.Frame(content_frame, bg=ModernTheme.BG_CARD)
            title_frame.pack(pady=(0, SizeConfig.PADDING_LARGE))
            
            # 居中对齐标题
            title_content = tk.Frame(title_frame, bg=ModernTheme.BG_CARD)
            title_content.pack()
            
            if icon:
                icon_label = tk.Label(title_content, text=icon, font=FontConfig.HEADER_FONT,
                                    bg=ModernTheme.BG_CARD, fg=ModernTheme.SECONDARY_COLOR)
                icon_label.pack(side='left', padx=(0, SizeConfig.PADDING_SMALL))
            
            if title:
                title_label = tk.Label(title_content, text=title, font=FontConfig.SUBTITLE_FONT,
                                     bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_PRIMARY)
                title_label.pack(side='left')
        
        # 内容区域
        if content:
            content_label = tk.Label(content_frame, text=content, font=FontConfig.BODY_FONT,
                                   bg=ModernTheme.BG_CARD, fg=ModernTheme.TEXT_SECONDARY,
                                   justify='center', wraplength=400)
            content_label.pack()
        
        return card, content_frame
    
    @staticmethod
    def create_modern_button(parent, text="", icon="", command=None, style="primary", **kwargs):
        """创建现代化按钮"""
        # 根据样式选择颜色
        style_colors = {
            'primary': (ModernTheme.SECONDARY_COLOR, ModernTheme.TEXT_WHITE),
            'success': (ModernTheme.SUCCESS_COLOR, ModernTheme.TEXT_WHITE),
            'warning': (ModernTheme.WARNING_COLOR, ModernTheme.TEXT_WHITE),
            'danger': (ModernTheme.ACCENT_COLOR, ModernTheme.TEXT_WHITE),
            'secondary': (ModernTheme.BG_SECONDARY, ModernTheme.TEXT_PRIMARY),
            'outline': (ModernTheme.BG_CARD, ModernTheme.SECONDARY_COLOR)
        }
        
        bg_color, fg_color = style_colors.get(style, style_colors['primary'])
        
        # 按钮文本
        button_text = f"{icon} {text}" if icon else text
        
        # 创建按钮
        button = tk.Button(parent, text=button_text, command=command,
                          font=FontConfig.BUTTON_FONT, bg=bg_color, fg=fg_color,
                          relief="flat", bd=0, cursor="hand2",
                          padx=SizeConfig.PADDING_MEDIUM, pady=SizeConfig.PADDING_SMALL,
                          **kwargs)
        
        # 添加悬停效果
        def on_enter(e):
            button.config(bg=ModernTheme.HOVER_COLOR if style != 'outline' else ModernTheme.BG_SECONDARY)
        
        def on_leave(e):
            button.config(bg=bg_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
        return button
    
    @staticmethod
    def create_modern_entry(parent, placeholder="", show=None, **kwargs):
        """创建现代化输入框"""
        # 容器框架
        container = tk.Frame(parent, bg=ModernTheme.BG_CARD, relief="solid", bd=1, 
                           highlightbackground=ModernTheme.BORDER_COLOR, highlightthickness=1)
        
        # 输入框
        entry_kwargs = {k: v for k, v in kwargs.items() if k not in ['width']}
        entry = tk.Entry(container, font=FontConfig.BODY_FONT, bg=ModernTheme.BG_CARD,
                        fg=ModernTheme.TEXT_PRIMARY, relief="flat", bd=0,
                        insertbackground=ModernTheme.SECONDARY_COLOR, **entry_kwargs)
        
        if show:
            entry.config(show=show)
            
        entry.pack(fill='both', expand=True, padx=SizeConfig.PADDING_MEDIUM, 
                  pady=SizeConfig.PADDING_SMALL)
        
        # 占位符功能
        if placeholder:
            entry.insert(0, placeholder)
            entry.config(fg=ModernTheme.TEXT_MUTED)
            
            def on_focus_in(e):
                if entry.get() == placeholder:
                    entry.delete(0, 'end')
                    entry.config(fg=ModernTheme.TEXT_PRIMARY)
                container.config(highlightbackground=ModernTheme.SECONDARY_COLOR, 
                               highlightthickness=2)
            
            def on_focus_out(e):
                if not entry.get():
                    entry.insert(0, placeholder)
                    entry.config(fg=ModernTheme.TEXT_MUTED)
                container.config(highlightbackground=ModernTheme.BORDER_COLOR,
                               highlightthickness=1)
            
            entry.bind('<FocusIn>', on_focus_in)
            entry.bind('<FocusOut>', on_focus_out)
        
        # 悬停效果
        def on_enter(e):
            if container.cget('highlightthickness') == 1:
                container.config(highlightbackground=ModernTheme.HOVER_COLOR)
        
        def on_leave(e):
            if container.cget('highlightthickness') == 1:
                container.config(highlightbackground=ModernTheme.BORDER_COLOR)
        
        entry.bind('<Enter>', on_enter)
        entry.bind('<Leave>', on_leave)
        
        return container, entry
    
    @staticmethod
    def create_progress_bar(parent, value=0, maximum=100, **kwargs):
        """创建现代化进度条"""
        # 背景条
        bg_frame = tk.Frame(parent, bg=ModernTheme.BG_SECONDARY, height=8, **kwargs)
        bg_frame.pack_propagate(False)
        
        # 进度条
        progress_width = int((value / maximum) * kwargs.get('width', 200))
        progress_frame = tk.Frame(bg_frame, bg=ModernTheme.SECONDARY_COLOR, height=8, width=progress_width)
        progress_frame.pack(anchor='w')
        
        return bg_frame, progress_frame
    
    @staticmethod
    def create_badge(parent, text="", style="primary", **kwargs):
        """创建徽章"""
        style_colors = {
            'primary': ModernTheme.SECONDARY_COLOR,
            'success': ModernTheme.SUCCESS_COLOR,
            'warning': ModernTheme.WARNING_COLOR,
            'danger': ModernTheme.ACCENT_COLOR,
            'info': ModernTheme.INFO_COLOR
        }
        
        bg_color = style_colors.get(style, ModernTheme.SECONDARY_COLOR)
        
        badge = tk.Label(parent, text=text, font=FontConfig.CAPTION_FONT,
                        bg=bg_color, fg=ModernTheme.TEXT_WHITE,
                        padx=SizeConfig.PADDING_SMALL, pady=2, **kwargs)
        
        return badge

# ========== 主题应用器 ==========
class ThemeApplier:
    """主题应用器"""
    
    @staticmethod
    def apply_modern_theme():
        """应用现代化主题到ttk组件"""
        style = ttk.Style()
        
        # 配置Treeview样式
        style.configure("Modern.Treeview",
                       background=ModernTheme.BG_CARD,
                       foreground=ModernTheme.TEXT_PRIMARY,
                       fieldbackground=ModernTheme.BG_CARD,
                       borderwidth=0,
                       font=FontConfig.BODY_FONT)
        
        style.configure("Modern.Treeview.Heading",
                       background=ModernTheme.PRIMARY_COLOR,
                       foreground=ModernTheme.TEXT_WHITE,
                       font=FontConfig.HEADER_FONT,
                       relief="flat")
        
        # 配置Combobox样式
        style.configure("Modern.TCombobox",
                       fieldbackground=ModernTheme.BG_CARD,
                       background=ModernTheme.BG_CARD,
                       foreground=ModernTheme.TEXT_PRIMARY,
                       borderwidth=1,
                       relief="solid")
        
        # 配置Scrollbar样式
        style.configure("Modern.Vertical.TScrollbar",
                       background=ModernTheme.BG_SECONDARY,
                       troughcolor=ModernTheme.BG_PRIMARY,
                       borderwidth=0,
                       arrowcolor=ModernTheme.TEXT_SECONDARY)

if __name__ == "__main__":
    # 测试主题
    root = tk.Tk()
    root.title("现代化主题测试")
    root.geometry("600x400")
    root.configure(bg=ModernTheme.BG_PRIMARY)
    
    # 应用主题
    ThemeApplier.apply_modern_theme()
    
    # 测试组件
    card, content = UIUtils.create_card(root, title="测试卡片", icon="📊", width=300, height=200)
    card.pack(padx=20, pady=20)
    
    btn = UIUtils.create_modern_button(content, text="测试按钮", icon="🔥", style="primary")
    btn.pack(pady=10)
    
    root.mainloop() 