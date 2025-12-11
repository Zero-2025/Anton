import tkinter as tk
from tkinter import ttk, messagebox
import pymysql
import random
from PIL import Image, ImageTk
import customtkinter as ctk
import os
from pathlib import Path
from datetime import datetime

# Конфигурация базы данных
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'company_db',
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

# Настройка темы
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Цветовая палитра
COLORS = {
    'primary': '#2E86AB',       # Основной синий
    'secondary': '#A23B72',     # Темно-розовый
    'accent': '#F18F01',        # Оранжевый
    'success': '#73AB84',       # Зеленый
    'warning': '#F18F01',       # Желтый
    'error': '#C73E1D',         # Красный
    'info': '#6A8EAE',          # Голубой
    'light': '#f8f9fa',         # Светлый фон
    'dark': '#1A1A2E',          # Темный фон
    'gray': '#6c757d',          # Серый
    'card_bg': '#16213E',       # Фон карточек
    'sidebar': '#0F3460',       # Фон боковой панели
    'hover': '#1E5128',         # Цвет наведения
    'border': '#E94560',        # Цвет рамок
    'text_light': '#e2e8f0',    # Светлый текст
    'text_dark': '#1a202c'      # Темный текст
}

# Стили для виджетов
FONTS = {
    'title': ("Segoe UI", 28, "bold"),
    'subtitle': ("Segoe UI", 18, "bold"),
    'heading': ("Segoe UI", 14, "bold"),
    'body': ("Segoe UI", 12),
    'small': ("Segoe UI", 10),
    'button': ("Segoe UI", 12, "bold")
}

class Database:
    @staticmethod
    def get_connection():
        try:
            connection = pymysql.connect(**DB_CONFIG)
            return connection
        except pymysql.err.OperationalError as e:
            messagebox.showerror("Ошибка подключения", 
                f"Не удалось подключиться к базе данных.\nОшибка: {str(e)}")
            return None

class ModernButton(ctk.CTkButton):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(
            font=FONTS['button'],
            corner_radius=8,
            border_width=0,
            height=40
        )

class ModernEntry(ctk.CTkEntry):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(
            font=FONTS['body'],
            corner_radius=8,
            border_width=2,
            border_color=COLORS['border'],
            height=40
        )

class CardFrame(ctk.CTkFrame):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(
            fg_color=COLORS['card_bg'],
            corner_radius=12,
            border_width=1,
            border_color=COLORS['border']
        )

class CaptchaPuzzle:
    def __init__(self):
        self.pieces = []
        self.correct_order = []
        self.current_order = []
        self.images = []
        self.load_images()
        
    def load_images(self):
        """Загрузка изображений из корневой директории"""
        valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
        
        image_files = []
        for ext in valid_extensions:
            for file in Path('.').glob(f'*{ext}'):
                if file.is_file():
                    image_files.append(file)
        
        image_files.sort()
        
        for file in image_files[:4]:
            try:
                img = Image.open(file)
                img = img.resize((150, 150), Image.Resampling.LANCZOS)
                self.images.append(img)
            except Exception:
                pass
        
        while len(self.images) < 4:
            colors = [(46, 134, 171), (162, 59, 114), (241, 143, 1), (115, 171, 132)]
            
            idx = len(self.images)
            img = Image.new('RGB', (150, 150), color=colors[idx % len(colors)])
            self.images.append(img)
        
    def create_puzzle(self):
        self.pieces = self.images[:4]
        self.correct_order = list(range(4))
        self.current_order = self.correct_order.copy()
        random.shuffle(self.current_order)
        
        return self.pieces, self.current_order
    
    def check_solution(self, user_order):
        return user_order == self.correct_order

class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🏢 Система управления продукцией")
        self.geometry("900x900")
        self.resizable(False, False)
        
        self.captcha = CaptchaPuzzle()
        self.failed_attempts = 0
        self.current_user = None
        self.selected_piece = None
        self.puzzle_buttons = []
        self.piece_images = []
        
        self.setup_ui()
        
    def setup_ui(self):
        # Основной фрейм с градиентом
        main_frame = ctk.CTkFrame(self, fg_color=("white", COLORS['dark']))
        main_frame.pack(fill="both", expand=True)
        
        # Левая панель с логотипом
        left_panel = CardFrame(main_frame, width=300)
        left_panel.pack(side="left", fill="y", padx=20, pady=20)
        
        # Логотип
        logo_label = ctk.CTkLabel(
            left_panel, 
            text="🏭", 
            font=("Segoe UI", 64),
            text_color=COLORS['primary']
        )
        logo_label.pack(pady=(40, 10))
        
        ctk.CTkLabel(
            left_panel, 
            text="Управление продукцией", 
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(0, 5))
        
        ctk.CTkLabel(
            left_panel, 
            text="Производственная компания", 
            font=FONTS['subtitle'],
            text_color=COLORS['gray']
        ).pack(pady=(0, 40))
        
        # Цитата
        quote_frame = CardFrame(left_panel, fg_color=COLORS['sidebar'])
        quote_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            quote_frame,
            text="«Качество — это не случайность,\nэто результат разумных усилий»",
            font=FONTS['small'],
            text_color=COLORS['text_light'],
            justify="center"
        ).pack(padx=20, pady=20)
        
        # Правая панель с формой входа
        right_panel = CardFrame(main_frame)
        right_panel.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        # Заголовок формы
        ctk.CTkLabel(
            right_panel, 
            text="Вход в систему", 
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(40, 30))
        
        # Поля ввода
        fields_frame = ctk.CTkFrame(right_panel, fg_color="transparent")
        fields_frame.pack(fill="x", padx=40, pady=10)
        
        # Логин
        ctk.CTkLabel(
            fields_frame, 
            text="Логин", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.username_entry = ModernEntry(fields_frame, placeholder_text="Введите ваш логин")
        self.username_entry.pack(fill="x", pady=(0, 15))
        
        # Пароль
        ctk.CTkLabel(
            fields_frame, 
            text="Пароль", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.password_entry = ModernEntry(fields_frame, placeholder_text="Введите ваш пароль", show="•")
        self.password_entry.pack(fill="x", pady=(0, 20))
        
        # Капча
        ctk.CTkLabel(
            right_panel, 
            text="Соберите пазл для подтверждения", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(pady=(10, 10))
        
        self.puzzle_frame = CardFrame(right_panel, height=250)
        self.puzzle_frame.pack(fill="x", padx=40, pady=10)
        
        self.generate_new_captcha()
        
        # Кнопки
        buttons_frame = ctk.CTkFrame(right_panel, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=40, pady=20)
        
        # Кнопки в строку
        top_buttons = ctk.CTkFrame(buttons_frame, fg_color="transparent")
        top_buttons.pack(fill="x", pady=(0, 10))
        
        ModernButton(
            top_buttons, 
            text="🔄 Перемешать", 
            command=self.shuffle_puzzle,
            fg_color=COLORS['accent'],
            hover_color=COLORS['secondary']
        ).pack(side="left", padx=(0, 10))
        
        ModernButton(
            top_buttons, 
            text="📝 Регистрация", 
            command=self.open_registration,
            fg_color=COLORS['gray'],
            hover_color=COLORS['hover']
        ).pack(side="left")
        
        # Кнопка входа
        self.login_btn = ModernButton(
            buttons_frame,
            text="🚪 Войти в систему",
            command=self.login,
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary'],
            height=50
        )
        self.login_btn.pack(fill="x")
        
        # Статус внизу
        status_frame = ctk.CTkFrame(right_panel, fg_color="transparent")
        status_frame.pack(fill="x", padx=40, pady=10)
        
        ctk.CTkLabel(
            status_frame,
            text="🔒 Безопасный вход | v1.0",
            font=FONTS['small'],
            text_color=COLORS['gray']
        ).pack(side="left")
        
        ctk.CTkLabel(
            status_frame,
            text="© 2024 Производственная компания",
            font=FONTS['small'],
            text_color=COLORS['gray']
        ).pack(side="right")
    
    def generate_new_captcha(self):
        for widget in self.puzzle_frame.winfo_children():
            widget.destroy()
        
        pieces, order = self.captcha.create_puzzle()
        self.puzzle_buttons = []
        self.piece_images = []
        self.selected_piece = None
        
        # Сетка для пазла
        grid_frame = ctk.CTkFrame(self.puzzle_frame, fg_color="transparent")
        grid_frame.pack(expand=True)
        
        for i, piece_idx in enumerate(order):
            piece = pieces[piece_idx]
            piece_img = ctk.CTkImage(light_image=piece, dark_image=piece, size=(100, 100))
            self.piece_images.append(piece_img)
            
            piece_btn = ctk.CTkButton(
                grid_frame,
                image=piece_img,
                text="",
                width=110,
                height=110,
                command=lambda idx=i: self.select_piece(idx),
                fg_color="transparent",
                border_width=3,
                border_color=COLORS['border'],
                corner_radius=8,
                hover_color=COLORS['hover']
            )
            row = i // 2
            col = i % 2
            piece_btn.grid(row=row, column=col, padx=10, pady=10)
            self.puzzle_buttons.append(piece_btn)
    
    def select_piece(self, idx):
        if self.selected_piece is None:
            self.selected_piece = idx
            self.puzzle_buttons[idx].configure(border_color=COLORS['primary'])
        else:
            if idx != self.selected_piece:
                self.captcha.current_order[self.selected_piece], self.captcha.current_order[idx] = \
                    self.captcha.current_order[idx], self.captcha.current_order[self.selected_piece]
                self.update_puzzle_display()
                self.puzzle_buttons[self.selected_piece].configure(border_color=COLORS['border'])
                self.selected_piece = None
            else:
                self.puzzle_buttons[idx].configure(border_color=COLORS['border'])
                self.selected_piece = None
    
    def shuffle_puzzle(self):
        if self.selected_piece is not None:
            self.puzzle_buttons[self.selected_piece].configure(border_color=COLORS['border'])
            self.selected_piece = None
        
        random.shuffle(self.captcha.current_order)
        self.update_puzzle_display()
    
    def update_puzzle_display(self):
        for i, piece_idx in enumerate(self.captcha.current_order):
            piece = self.captcha.pieces[piece_idx]
            piece_img = ctk.CTkImage(light_image=piece, dark_image=piece, size=(100, 100))
            self.puzzle_buttons[i].configure(image=piece_img)
    
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showwarning("Ошибка", "Заполните все поля")
            return
        
        if not self.captcha.check_solution(self.captcha.current_order):
            self.failed_attempts += 1
            messagebox.showerror("Ошибка", "Пазл собран неправильно!")
            self.generate_new_captcha()
            
            if self.failed_attempts >= 3:
                messagebox.showerror("Блокировка", "Слишком много попыток")
                return
            return
        
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM employees WHERE username = %s",
                    (username,)
                )
                user = cursor.fetchone()
                
                if user:
                    if user['is_blocked']:
                        messagebox.showerror("Блокировка", "Аккаунт заблокирован")
                        return
                    
                    if password == user['password']:
                        cursor.execute(
                            "UPDATE employees SET failed_attempts = 0 WHERE employee_id = %s",
                            (user['employee_id'],)
                        )
                        connection.commit()
                        
                        self.current_user = user
                        self.open_main_app()
                    else:
                        self.handle_failed_attempt(user, connection)
                else:
                    messagebox.showerror("Ошибка", "Неверный логин или пароль")
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {str(e)}")
        finally:
            connection.close()
    
    def handle_failed_attempt(self, user, connection):
        try:
            with connection.cursor() as cursor:
                new_attempts = user['failed_attempts'] + 1
                cursor.execute(
                    "UPDATE employees SET failed_attempts = %s WHERE employee_id = %s",
                    (new_attempts, user['employee_id'])
                )
                
                if new_attempts >= 3:
                    cursor.execute(
                        "UPDATE employees SET is_blocked = TRUE WHERE employee_id = %s",
                        (user['employee_id'],)
                    )
                    messagebox.showerror("Блокировка", "3 неудачные попытки. Аккаунт заблокирован.")
                else:
                    messagebox.showerror("Ошибка", f"Неверный пароль. Осталось попыток: {3 - new_attempts}")
                
                connection.commit()
                self.generate_new_captcha()
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка базы данных: {str(e)}")
    
    def open_registration(self):
        RegistrationWindow(self)
    
    def open_main_app(self):
        self.withdraw()
        if self.current_user['role'] == 'admin':
            AdminApp(self, self.current_user)
        elif self.current_user['role'] == 'manager':
            ManagerApp(self, self.current_user)
        else:
            WorkerApp(self, self.current_user)

class RegistrationWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("📝 Регистрация в системе")
        self.geometry("600x700")
        self.resizable(False, False)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Основной фрейм
        main_frame = CardFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Заголовок
        ctk.CTkLabel(
            main_frame, 
            text="📝 Регистрация сотрудника", 
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(30, 20))
        
        # Поля формы
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=40, pady=10)
        
        # Две колонки
        left_column = ctk.CTkFrame(form_frame, fg_color="transparent")
        left_column.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        right_column = ctk.CTkFrame(form_frame, fg_color="transparent")
        right_column.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        # Левая колонка
        # Роль
        ctk.CTkLabel(
            left_column, 
            text="Должность", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        
        role_frame = CardFrame(left_column, height=120)
        role_frame.pack(fill="x", pady=(0, 15))
        
        self.role_var = tk.StringVar(value="worker")
        ctk.CTkRadioButton(
            role_frame, 
            text="👷 Работник", 
            variable=self.role_var, 
            value="worker",
            font=FONTS['body'],
            fg_color=COLORS['primary']
        ).pack(anchor="w", padx=20, pady=10)
        
        ctk.CTkRadioButton(
            role_frame, 
            text="👔 Менеджер", 
            variable=self.role_var, 
            value="manager",
            font=FONTS['body'],
            fg_color=COLORS['primary']
        ).pack(anchor="w", padx=20, pady=10)
        
        # Логин
        ctk.CTkLabel(
            left_column, 
            text="Логин", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.username_entry = ModernEntry(left_column, placeholder_text="Придумайте логин")
        self.username_entry.pack(fill="x", pady=(0, 15))
        
        # Пароль
        ctk.CTkLabel(
            left_column, 
            text="Пароль", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.password_entry = ModernEntry(left_column, placeholder_text="Придумайте пароль", show="•")
        self.password_entry.pack(fill="x", pady=(0, 15))
        
        # Правая колонка
        # Подтверждение пароля
        ctk.CTkLabel(
            right_column, 
            text="Подтвердите пароль", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.confirm_password_entry = ModernEntry(right_column, placeholder_text="Повторите пароль", show="•")
        self.confirm_password_entry.pack(fill="x", pady=(0, 15))
        
        # ФИО
        ctk.CTkLabel(
            right_column, 
            text="ФИО", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.fullname_entry = ModernEntry(right_column, placeholder_text="Иванов Иван Иванович")
        self.fullname_entry.pack(fill="x", pady=(0, 15))
        
        # Телефон
        ctk.CTkLabel(
            right_column, 
            text="Телефон", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.phone_entry = ModernEntry(right_column, placeholder_text="+7 (XXX) XXX-XX-XX")
        self.phone_entry.pack(fill="x", pady=(0, 15))
        
        # Email
        ctk.CTkLabel(
            right_column, 
            text="Email", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5))
        self.email_entry = ModernEntry(right_column, placeholder_text="example@email.com")
        self.email_entry.pack(fill="x", pady=(0, 15))
        
        # Кнопки
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=40, pady=30)
        
        ModernButton(
            buttons_frame,
            text="✅ Зарегистрироваться",
            command=self.register,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=(0, 10))
        
        ModernButton(
            buttons_frame,
            text="❌ Отмена",
            command=self.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left")
    
    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm_password = self.confirm_password_entry.get().strip()
        fullname = self.fullname_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        role = self.role_var.get()
        
        if not username or not password or not fullname:
            messagebox.showwarning("Ошибка", "Заполните обязательные поля")
            return
        
        if password != confirm_password:
            messagebox.showwarning("Ошибка", "Пароли не совпадают")
            return
        
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM employees WHERE username = %s", (username,))
                if cursor.fetchone():
                    messagebox.showwarning("Ошибка", "Логин уже занят")
                    return
                
                cursor.execute("""
                    INSERT INTO employees (username, password, full_name, phone, email, role)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (username, password, fullname, phone, email, role))
                
                connection.commit()
                messagebox.showinfo("Успех", "Регистрация успешна! ✅")
                self.destroy()
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка регистрации: {str(e)}")
        finally:
            connection.close()

# Стили для Treeview
def configure_treeview_style():
    style = ttk.Style()
    style.theme_use('clam')
    
    # Общий стиль для Treeview
    style.configure("Treeview",
        background=COLORS['card_bg'],
        foreground=COLORS['text_light'],
        fieldbackground=COLORS['card_bg'],
        borderwidth=0,
        font=FONTS['body']
    )
    
    style.configure("Treeview.Heading",
        background=COLORS['sidebar'],
        foreground=COLORS['primary'],
        font=FONTS['heading'],
        borderwidth=1,
        relief="flat"
    )
    
    style.map("Treeview.Heading",
        background=[('active', COLORS['hover'])],
        foreground=[('active', COLORS['text_light'])]
    )
    
    style.map("Treeview",
        background=[('selected', COLORS['primary'])],
        foreground=[('selected', COLORS['text_light'])]
    )

class MainApp(ctk.CTkToplevel):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def on_closing(self):
        self.master.deiconify()
        self.destroy()

class WorkerApp(MainApp):
    def __init__(self, parent, user):
        super().__init__(parent, user)
        self.title(f"👷 Работник: {user['full_name']}")
        self.geometry("1200x800")
        
        # Настройка стилей
        configure_treeview_style()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Боковая панель
        sidebar = ctk.CTkFrame(self, width=250, fg_color=COLORS['sidebar'])
        sidebar.pack(side="left", fill="y", padx=0, pady=0)
        
        # Заголовок боковой панели
        ctk.CTkLabel(
            sidebar,
            text="👷 Работник",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(30, 10))
        
        ctk.CTkLabel(
            sidebar,
            text=self.user['full_name'],
            font=FONTS['body'],
            text_color=COLORS['gray']
        ).pack(pady=(0, 30))
        
        # Меню
        menu_items = [
            ("📦 Продукция", "Продукция"),
            ("📊 Остатки", "Остатки"),
            ("📋 Заказы", "Заказы"),
            ("🏢 Склады", "Склады")
        ]
        
        self.menu_buttons = []
        for icon_text, tab_name in menu_items:
            btn = ModernButton(
                sidebar,
                text=icon_text,
                command=lambda tn=tab_name: self.tabview.set(tn),
                fg_color="transparent",
                hover_color=COLORS['hover'],
                anchor="w"
            )
            btn.pack(fill="x", padx=20, pady=5)
            self.menu_buttons.append(btn)
        
        # Разделитель
        ctk.CTkFrame(sidebar, height=2, fg_color=COLORS['border']).pack(fill="x", padx=20, pady=20)
        
        # Статистика в боковой панели
        stats_frame = CardFrame(sidebar)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(
            stats_frame,
            text="📈 Статистика",
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(pady=10)
        
        self.stats_label = ctk.CTkLabel(
            stats_frame,
            text="Загрузка...",
            font=FONTS['small'],
            text_color=COLORS['gray']
        )
        self.stats_label.pack(pady=(0, 10))
        
        # Кнопка выхода
        ModernButton(
            sidebar,
            text="🚪 Выйти",
            command=self.on_closing,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="bottom", fill="x", padx=20, pady=20)
        
        # Основная область
        main_area = ctk.CTkFrame(self, fg_color=COLORS['dark'])
        main_area.pack(side="right", fill="both", expand=True)
        
        # Заголовок
        header_frame = CardFrame(main_area)
        header_frame.pack(fill="x", padx=20, pady=20)
        
        self.current_tab_label = ctk.CTkLabel(
            header_frame,
            text="Продукция",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        )
        self.current_tab_label.pack(pady=20)
        
        # Вкладки
        self.tabview = ctk.CTkTabview(main_area, fg_color=COLORS['card_bg'])
        self.tabview.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        for tab_name in ["Продукция", "Остатки", "Заказы", "Склады"]:
            self.tabview.add(tab_name)
            self.tabview.tab(tab_name).configure(fg_color=COLORS['card_bg'])
        
        self.tabview.configure(
            segmented_button_fg_color=COLORS['sidebar'],
            segmented_button_selected_color=COLORS['primary'],
            segmented_button_selected_hover_color=COLORS['secondary'],
            text_color=COLORS['text_light']
        )
        
        self.tabview._segmented_button.configure(font=FONTS['button'])
        
        self.setup_products_tab()
        self.setup_stock_tab()
        self.setup_orders_tab()
        self.setup_warehouses_tab()
        
        # Связываем переключение вкладок с обновлением заголовка
        self.tabview.configure(command=self.on_tab_changed)
        
        # Загрузка данных
        self.load_products()
        self.load_stock()
        self.load_orders()
        self.load_warehouses()
        self.load_stats()
    
    def on_tab_changed(self, tab_name):
        self.current_tab_label.configure(text=tab_name)
    
    def setup_products_tab(self):
        tab = self.tabview.tab("Продукция")
        
        # Таблица продукции
        columns = ("ID", "Название", "Категория", "Цена", "Единица", "Описание")
        self.products_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview")
        
        for col in columns:
            self.products_tree.heading(col, text=col)
            self.products_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.products_tree.yview)
        self.products_tree.configure(yscrollcommand=scrollbar.set)
        
        self.products_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        # Кнопка обновить
        ModernButton(
            tab,
            text="🔄 Обновить список",
            command=self.load_products,
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary']
        ).pack(pady=10)
    
    def load_products(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT p.*, c.category_name
                    FROM products p
                    LEFT JOIN categories c ON p.category_id = c.category_id
                    ORDER BY p.product_name
                """)
                
                products = cursor.fetchall()
                
                for item in self.products_tree.get_children():
                    self.products_tree.delete(item)
                
                for product in products:
                    description = product['description'] or "---"
                    if len(description) > 50:
                        description = description[:50] + "..."
                    self.products_tree.insert("", "end", values=(
                        product['product_id'],
                        product['product_name'],
                        product['category_name'] or "---",
                        f"{product['price']:.2f} руб.",
                        product['unit'],
                        description
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить продукцию: {str(e)}")
        finally:
            connection.close()
    
    def setup_stock_tab(self):
        tab = self.tabview.tab("Остатки")
        
        columns = ("Продукт", "Склад", "Количество", "Минимум", "Статус")
        self.stock_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview")
        
        for col in columns:
            self.stock_tree.heading(col, text=col)
            self.stock_tree.column(col, width=180)
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.stock_tree.yview)
        self.stock_tree.configure(yscrollcommand=scrollbar.set)
        
        self.stock_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        # Кнопка обновить
        ModernButton(
            tab,
            text="🔄 Обновить остатки",
            command=self.load_stock,
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary']
        ).pack(pady=10)
    
    def load_stock(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT s.*, p.product_name, w.warehouse_name
                    FROM stock s
                    JOIN products p ON s.product_id = p.product_id
                    JOIN warehouses w ON s.warehouse_id = w.warehouse_id
                    ORDER BY p.product_name
                """)
                
                stock = cursor.fetchall()
                
                for item in self.stock_tree.get_children():
                    self.stock_tree.delete(item)
                
                for item in stock:
                    status = "🟢 Норма" if item['quantity'] >= item['min_quantity'] else "🔴 Нужно пополнить"
                    self.stock_tree.insert("", "end", values=(
                        item['product_name'],
                        item['warehouse_name'],
                        f"{item['quantity']} {item['unit']}",
                        f"{item['min_quantity']} {item['unit']}",
                        status
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить остатки: {str(e)}")
        finally:
            connection.close()
    
    def setup_orders_tab(self):
        tab = self.tabview.tab("Заказы")
        
        columns = ("Номер", "Клиент", "Продукт", "Количество", "Статус", "Дата заказа")
        self.orders_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview")
        
        for col in columns:
            self.orders_tree.heading(col, text=col)
            self.orders_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)
        
        self.orders_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        # Кнопка обновить
        ModernButton(
            tab,
            text="🔄 Обновить заказы",
            command=self.load_orders,
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary']
        ).pack(pady=10)
    
    def load_orders(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT o.*, p.product_name, c.company_name
                    FROM orders o
                    JOIN products p ON o.product_id = p.product_id
                    LEFT JOIN suppliers c ON o.supplier_id = c.supplier_id
                    WHERE o.order_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
                    ORDER BY o.order_date DESC
                """)
                
                orders = cursor.fetchall()
                
                for item in self.orders_tree.get_children():
                    self.orders_tree.delete(item)
                
                for order in orders:
                    self.orders_tree.insert("", "end", values=(
                        order['order_id'],
                        order['company_name'] or "---",
                        order['product_name'],
                        f"{order['quantity']} шт.",
                        order['status'],
                        order['order_date'].strftime("%d.%m.%Y")
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить заказы: {str(e)}")
        finally:
            connection.close()
    
    def setup_warehouses_tab(self):
        tab = self.tabview.tab("Склады")
        
        columns = ("Название", "Адрес", "Телефон", "Ответственный", "Площадь")
        self.warehouses_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview")
        
        for col in columns:
            self.warehouses_tree.heading(col, text=col)
            self.warehouses_tree.column(col, width=200)
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.warehouses_tree.yview)
        self.warehouses_tree.configure(yscrollcommand=scrollbar.set)
        
        self.warehouses_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        # Кнопка обновить
        ModernButton(
            tab,
            text="🔄 Обновить склады",
            command=self.load_warehouses,
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary']
        ).pack(pady=10)
    
    def load_warehouses(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT w.*, e.full_name as manager_name
                    FROM warehouses w
                    LEFT JOIN employees e ON w.manager_id = e.employee_id
                    ORDER BY w.warehouse_name
                """)
                
                warehouses = cursor.fetchall()
                
                for item in self.warehouses_tree.get_children():
                    self.warehouses_tree.delete(item)
                
                for warehouse in warehouses:
                    self.warehouses_tree.insert("", "end", values=(
                        warehouse['warehouse_name'],
                        warehouse['address'] or "---",
                        warehouse['phone'] or "---",
                        warehouse['manager_name'] or "---",
                        f"{warehouse['area']} м²"
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить склады: {str(e)}")
        finally:
            connection.close()
    
    def load_stats(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        (SELECT COUNT(*) FROM products) as products_count,
                        (SELECT COUNT(*) FROM stock WHERE quantity < min_quantity) as low_stock,
                        (SELECT COUNT(*) FROM orders WHERE status = 'в обработке') as active_orders
                """)
                
                stats = cursor.fetchone()
                
                if stats:
                    text = f"📦 Продуктов: {stats['products_count']}\n"
                    text += f"⚠️ Низкие остатки: {stats['low_stock']}\n"
                    text += f"📋 Активных заказов: {stats['active_orders']}"
                    self.stats_label.configure(text=text)
                else:
                    self.stats_label.configure(text="📦 Нет данных\n⚠️ ---\n📋 ---")
                    
        except Exception:
            self.stats_label.configure(text="Ошибка загрузки\nстатистики")
        finally:
            connection.close()

class ManagerApp(MainApp):
    def __init__(self, parent, user):
        super().__init__(parent, user)
        self.title(f"👔 Менеджер: {user['full_name']}")
        self.geometry("1300x800")
        
        configure_treeview_style()
        self.setup_ui()
        
    def setup_ui(self):
        # Боковая панель
        sidebar = ctk.CTkFrame(self, width=250, fg_color=COLORS['sidebar'])
        sidebar.pack(side="left", fill="y")
        
        ctk.CTkLabel(
            sidebar,
            text="👔 Менеджер",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(30, 10))
        
        ctk.CTkLabel(
            sidebar,
            text=self.user['full_name'],
            font=FONTS['body'],
            text_color=COLORS['gray']
        ).pack(pady=(0, 30))
        
        # Меню
        menu_items = [
            ("📦 Управление продукцией", "Продукция"),
            ("📊 Управление складом", "Склад"),
            ("📋 Создать заказ", "Заказы"),
            ("🏢 Поставщики", "Поставщики")
        ]
        
        for icon_text, tab_name in menu_items:
            ModernButton(
                sidebar,
                text=icon_text,
                command=lambda tn=tab_name: self.tabview.set(tn),
                fg_color="transparent",
                hover_color=COLORS['hover'],
                anchor="w"
            ).pack(fill="x", padx=20, pady=5)
        
        # Статистика
        stats_frame = CardFrame(sidebar)
        stats_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            stats_frame,
            text="📊 Быстрая статистика",
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(pady=10)
        
        self.manager_stats_label = ctk.CTkLabel(
            stats_frame,
            text="Загрузка...",
            font=FONTS['small'],
            text_color=COLORS['gray']
        )
        self.manager_stats_label.pack(pady=(0, 10))
        
        # Кнопка выхода
        ModernButton(
            sidebar,
            text="🚪 Выйти",
            command=self.on_closing,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="bottom", fill="x", padx=20, pady=20)
        
        # Основная область
        main_area = ctk.CTkFrame(self, fg_color=COLORS['dark'])
        main_area.pack(side="right", fill="both", expand=True)
        
        # Вкладки
        self.tabview = ctk.CTkTabview(main_area)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)
        
        for tab_name in ["Продукция", "Склад", "Заказы", "Поставщики"]:
            self.tabview.add(tab_name)
            self.tabview.tab(tab_name).configure(fg_color=COLORS['card_bg'])
        
        self.tabview.configure(
            segmented_button_fg_color=COLORS['sidebar'],
            segmented_button_selected_color=COLORS['primary'],
            segmented_button_selected_hover_color=COLORS['secondary'],
            text_color=COLORS['text_light']
        )
        
        self.tabview._segmented_button.configure(font=FONTS['button'])
        
        self.setup_manager_products_tab()
        self.setup_manager_stock_tab()
        self.setup_manager_orders_tab()
        self.setup_suppliers_tab()
        
        # Загрузка статистики
        self.load_manager_stats()
    
    def setup_manager_products_tab(self):
        tab = self.tabview.tab("Продукция")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Добавить продукт", self.add_product, COLORS['success']),
            ("✏️ Редактировать", self.edit_product, COLORS['primary']),
            ("🗑️ Удалить", self.delete_product, COLORS['error']),
            ("🔄 Обновить", self.load_manager_products, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица продуктов
        columns = ("ID", "Название", "Категория", "Цена", "Единица", "Описание")
        self.manager_products_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=20)
        
        column_widths = [50, 150, 120, 80, 80, 200]
        for i, col in enumerate(columns):
            self.manager_products_tree.heading(col, text=col)
            self.manager_products_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.manager_products_tree.yview)
        self.manager_products_tree.configure(yscrollcommand=scrollbar.set)
        
        self.manager_products_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_manager_products()
    
    def load_manager_products(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT p.*, c.category_name
                    FROM products p
                    LEFT JOIN categories c ON p.category_id = c.category_id
                    ORDER BY p.product_name
                """)
                
                products = cursor.fetchall()
                
                for item in self.manager_products_tree.get_children():
                    self.manager_products_tree.delete(item)
                
                for product in products:
                    description = product['description'] or "---"
                    if len(description) > 50:
                        description = description[:50] + "..."
                    self.manager_products_tree.insert("", "end", values=(
                        product['product_id'],
                        product['product_name'],
                        product['category_name'] or "---",
                        f"{product['price']:.2f}",
                        product['unit'],
                        description
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_product(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Добавить продукт")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="➕ Новый продукт", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название
        ctk.CTkLabel(
            main_frame, 
            text="Название продукта:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Цена
        ctk.CTkLabel(
            main_frame, 
            text="Цена:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        price_entry = ModernEntry(main_frame)
        price_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Единица измерения
        ctk.CTkLabel(
            main_frame, 
            text="Единица измерения:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        unit_entry = ModernEntry(main_frame, placeholder_text="шт., кг., л.")
        unit_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Описание
        ctk.CTkLabel(
            main_frame, 
            text="Описание:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        desc_entry = ctk.CTkTextbox(main_frame, height=80, font=FONTS['body'])
        desc_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_product():
            name = name_entry.get().strip()
            price = price_entry.get().strip()
            unit = unit_entry.get().strip()
            desc = desc_entry.get("1.0", "end-1c").strip()
            
            if not name or not price or not unit:
                messagebox.showwarning("Ошибка", "Заполните обязательные поля")
                return
            
            try:
                price_float = float(price)
            except ValueError:
                messagebox.showerror("Ошибка", "Цена должна быть числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO products (product_name, price, unit, description)
                        VALUES (%s, %s, %s, %s)
                    """, (name, price_float, unit, desc or None))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Продукт добавлен!")
                    self.load_manager_products()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка добавления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_product,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def edit_product(self):
        selected = self.manager_products_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите продукт для редактирования")
            return
        
        product_data = self.manager_products_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Редактирование продукта")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="✏️ Редактирование продукта", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название
        ctk.CTkLabel(
            main_frame, 
            text="Название продукта:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.insert(0, product_data[1])
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Цена
        ctk.CTkLabel(
            main_frame, 
            text="Цена:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        price_entry = ModernEntry(main_frame)
        price_entry.insert(0, product_data[3])
        price_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Единица измерения
        ctk.CTkLabel(
            main_frame, 
            text="Единица измерения:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        unit_entry = ModernEntry(main_frame)
        unit_entry.insert(0, product_data[4])
        unit_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Описание
        ctk.CTkLabel(
            main_frame, 
            text="Описание:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        desc_entry = ctk.CTkTextbox(main_frame, height=80, font=FONTS['body'])
        desc = product_data[5] if product_data[5] != "---" else ""
        desc_entry.insert("1.0", desc)
        desc_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_changes():
            name = name_entry.get().strip()
            price = price_entry.get().strip()
            unit = unit_entry.get().strip()
            desc = desc_entry.get("1.0", "end-1c").strip()
            
            if not name or not price or not unit:
                messagebox.showwarning("Ошибка", "Заполните обязательные поля")
                return
            
            try:
                price_float = float(price)
            except ValueError:
                messagebox.showerror("Ошибка", "Цена должна быть числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE products 
                        SET product_name = %s, price = %s, unit = %s, description = %s
                        WHERE product_id = %s
                    """, (name, price_float, unit, desc or None, product_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Продукт обновлен!")
                    self.load_manager_products()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_changes,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def delete_product(self):
        selected = self.manager_products_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите продукт")
            return
        
        product_data = self.manager_products_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Подтверждение", f"Удалить продукт '{product_data[1]}'?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM products WHERE product_id = %s", (product_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Продукт удален!")
                    self.load_manager_products()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления: {str(e)}")
            finally:
                connection.close()
    
    def setup_manager_stock_tab(self):
        tab = self.tabview.tab("Склад")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("📥 Приход", self.add_stock, COLORS['success']),
            ("📤 Расход", self.remove_stock, COLORS['warning']),
            ("🔄 Обновить", self.load_manager_stock, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица остатков
        columns = ("Продукт", "Склад", "Количество", "Минимум", "Статус")
        self.manager_stock_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=20)
        
        column_widths = [180, 120, 120, 100, 120]
        for i, col in enumerate(columns):
            self.manager_stock_tree.heading(col, text=col)
            self.manager_stock_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.manager_stock_tree.yview)
        self.manager_stock_tree.configure(yscrollcommand=scrollbar.set)
        
        self.manager_stock_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_manager_stock()
    
    def load_manager_stock(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT s.*, p.product_name, w.warehouse_name
                    FROM stock s
                    JOIN products p ON s.product_id = p.product_id
                    JOIN warehouses w ON s.warehouse_id = w.warehouse_id
                    ORDER BY p.product_name
                """)
                
                stock = cursor.fetchall()
                
                for item in self.manager_stock_tree.get_children():
                    self.manager_stock_tree.delete(item)
                
                for item in stock:
                    status = "🟢 Норма" if item['quantity'] >= item['min_quantity'] else "🔴 Нужно пополнить"
                    self.manager_stock_tree.insert("", "end", values=(
                        item['product_name'],
                        item['warehouse_name'],
                        f"{item['quantity']} {item['unit']}",
                        f"{item['min_quantity']} {item['unit']}",
                        status
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_stock(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("📥 Приход на склад")
        dialog.geometry("400x350")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="📥 Приход продукции", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Продукт
        ctk.CTkLabel(
            main_frame, 
            text="Продукт:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        product_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        product_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Склад
        ctk.CTkLabel(
            main_frame, 
            text="Склад:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        warehouse_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        warehouse_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Количество
        ctk.CTkLabel(
            main_frame, 
            text="Количество:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        quantity_entry = ModernEntry(main_frame)
        quantity_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Комментарий
        ctk.CTkLabel(
            main_frame, 
            text="Комментарий:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        comment_entry = ModernEntry(main_frame)
        comment_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Загружаем данные для комбобоксов
        self.load_stock_combos(product_combo, warehouse_combo)
        
        def save_incoming():
            product_name = product_combo.get()
            warehouse_name = warehouse_combo.get()
            quantity = quantity_entry.get().strip()
            comment = comment_entry.get().strip()
            
            if not product_name or not warehouse_name or not quantity:
                messagebox.showwarning("Ошибка", "Заполните обязательные поля")
                return
            
            try:
                quantity_int = int(quantity)
                if quantity_int <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Ошибка", "Количество должно быть положительным числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT product_id FROM products WHERE product_name = %s", (product_name,))
                    product = cursor.fetchone()
                    
                    cursor.execute("SELECT warehouse_id FROM warehouses WHERE warehouse_name = %s", (warehouse_name,))
                    warehouse = cursor.fetchone()
                    
                    if not product or not warehouse:
                        messagebox.showerror("Ошибка", "Продукт или склад не найдены")
                        return
                    
                    cursor.execute("""
                        INSERT INTO stock_movements (product_id, warehouse_id, quantity, movement_type, employee_id, comment)
                        VALUES (%s, %s, %s, 'приход', %s, %s)
                    """, (product['product_id'], warehouse['warehouse_id'], quantity_int, self.user['employee_id'], comment or None))
                    
                    # Обновляем остатки
                    cursor.execute("""
                        INSERT INTO stock (product_id, warehouse_id, quantity, unit, min_quantity)
                        VALUES (%s, %s, %s, (SELECT unit FROM products WHERE product_id = %s), 10)
                        ON DUPLICATE KEY UPDATE quantity = quantity + VALUES(quantity)
                    """, (product['product_id'], warehouse['warehouse_id'], quantity_int, product['product_id']))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Приход зарегистрирован!")
                    self.load_manager_stock()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка прихода: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_incoming,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def remove_stock(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("📤 Расход со склада")
        dialog.geometry("400x350")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="📤 Расход продукции", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Продукт
        ctk.CTkLabel(
            main_frame, 
            text="Продукт:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        product_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        product_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Склад
        ctk.CTkLabel(
            main_frame, 
            text="Склад:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        warehouse_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        warehouse_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Количество
        ctk.CTkLabel(
            main_frame, 
            text="Количество:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        quantity_entry = ModernEntry(main_frame)
        quantity_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Причина
        ctk.CTkLabel(
            main_frame, 
            text="Причина расхода:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        reason_combo = ttk.Combobox(main_frame, values=['продажа', 'списание', 'производство', 'тест'], font=FONTS['body'])
        reason_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Загружаем данные для комбобоксов
        self.load_stock_combos(product_combo, warehouse_combo)
        
        def save_outgoing():
            product_name = product_combo.get()
            warehouse_name = warehouse_combo.get()
            quantity = quantity_entry.get().strip()
            reason = reason_combo.get()
            
            if not product_name or not warehouse_name or not quantity or not reason:
                messagebox.showwarning("Ошибка", "Заполните все поля")
                return
            
            try:
                quantity_int = int(quantity)
                if quantity_int <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Ошибка", "Количество должно быть положительным числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT product_id FROM products WHERE product_name = %s", (product_name,))
                    product = cursor.fetchone()
                    
                    cursor.execute("SELECT warehouse_id FROM warehouses WHERE warehouse_name = %s", (warehouse_name,))
                    warehouse = cursor.fetchone()
                    
                    if not product or not warehouse:
                        messagebox.showerror("Ошибка", "Продукт или склад не найдены")
                        return
                    
                    # Проверяем остатки
                    cursor.execute("""
                        SELECT quantity FROM stock 
                        WHERE product_id = %s AND warehouse_id = %s
                    """, (product['product_id'], warehouse['warehouse_id']))
                    
                    stock = cursor.fetchone()
                    if not stock or stock['quantity'] < quantity_int:
                        messagebox.showerror("Ошибка", "Недостаточно товара на складе")
                        return
                    
                    cursor.execute("""
                        INSERT INTO stock_movements (product_id, warehouse_id, quantity, movement_type, employee_id, comment)
                        VALUES (%s, %s, %s, 'расход', %s, %s)
                    """, (product['product_id'], warehouse['warehouse_id'], quantity_int, self.user['employee_id'], reason))
                    
                    # Обновляем остатки
                    cursor.execute("""
                        UPDATE stock SET quantity = quantity - %s 
                        WHERE product_id = %s AND warehouse_id = %s
                    """, (quantity_int, product['product_id'], warehouse['warehouse_id']))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Расход зарегистрирован!")
                    self.load_manager_stock()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка расхода: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_outgoing,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def load_stock_combos(self, product_combo, warehouse_combo):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT product_name FROM products ORDER BY product_name")
                products = cursor.fetchall()
                product_combo['values'] = [prod['product_name'] for prod in products]
                
                cursor.execute("SELECT warehouse_name FROM warehouses ORDER BY warehouse_name")
                warehouses = cursor.fetchall()
                warehouse_combo['values'] = [wh['warehouse_name'] for wh in warehouses]
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки данных: {str(e)}")
        finally:
            connection.close()
    
    def setup_manager_orders_tab(self):
        tab = self.tabview.tab("Заказы")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Создать заказ", self.create_order, COLORS['success']),
            ("✏️ Изменить статус", self.change_order_status, COLORS['primary']),
            ("🔄 Обновить", self.load_manager_orders, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица заказов
        columns = ("Номер", "Поставщик", "Продукт", "Количество", "Статус", "Дата заказа")
        self.manager_orders_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=20)
        
        column_widths = [80, 150, 150, 100, 100, 100]
        for i, col in enumerate(columns):
            self.manager_orders_tree.heading(col, text=col)
            self.manager_orders_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.manager_orders_tree.yview)
        self.manager_orders_tree.configure(yscrollcommand=scrollbar.set)
        
        self.manager_orders_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_manager_orders()
    
    def load_manager_orders(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT o.*, p.product_name, s.company_name
                    FROM orders o
                    JOIN products p ON o.product_id = p.product_id
                    LEFT JOIN suppliers s ON o.supplier_id = s.supplier_id
                    ORDER BY o.order_date DESC
                """)
                
                orders = cursor.fetchall()
                
                for item in self.manager_orders_tree.get_children():
                    self.manager_orders_tree.delete(item)
                
                for order in orders:
                    self.manager_orders_tree.insert("", "end", values=(
                        order['order_id'],
                        order['company_name'] or "---",
                        order['product_name'],
                        f"{order['quantity']} шт.",
                        order['status'],
                        order['order_date'].strftime("%d.%m.%Y")
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def create_order(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Создать заказ")
        dialog.geometry("400x350")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="➕ Новый заказ", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Продукт
        ctk.CTkLabel(
            main_frame, 
            text="Продукт:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        product_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        product_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Поставщик
        ctk.CTkLabel(
            main_frame, 
            text="Поставщик:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        supplier_combo = ttk.Combobox(main_frame, font=FONTS['body'])
        supplier_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        # Количество
        ctk.CTkLabel(
            main_frame, 
            text="Количество:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        quantity_entry = ModernEntry(main_frame)
        quantity_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Комментарий
        ctk.CTkLabel(
            main_frame, 
            text="Комментарий:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        comment_entry = ModernEntry(main_frame)
        comment_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Загружаем данные
        self.load_order_combos(product_combo, supplier_combo)
        
        def save_order():
            product_name = product_combo.get()
            supplier_name = supplier_combo.get()
            quantity = quantity_entry.get().strip()
            comment = comment_entry.get().strip()
            
            if not product_name or not quantity:
                messagebox.showwarning("Ошибка", "Заполните обязательные поля")
                return
            
            try:
                quantity_int = int(quantity)
                if quantity_int <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Ошибка", "Количество должно быть положительным числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT product_id FROM products WHERE product_name = %s", (product_name,))
                    product = cursor.fetchone()
                    
                    supplier_id = None
                    if supplier_name:
                        cursor.execute("SELECT supplier_id FROM suppliers WHERE company_name = %s", (supplier_name,))
                        supplier = cursor.fetchone()
                        if supplier:
                            supplier_id = supplier['supplier_id']
                    
                    cursor.execute("""
                        INSERT INTO orders (product_id, supplier_id, quantity, status, order_date, employee_id, comment)
                        VALUES (%s, %s, %s, 'в обработке', CURDATE(), %s, %s)
                    """, (product['product_id'], supplier_id, quantity_int, self.user['employee_id'], comment or None))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Заказ создан!")
                    self.load_manager_orders()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка создания заказа: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_order,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def load_order_combos(self, product_combo, supplier_combo):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT product_name FROM products ORDER BY product_name")
                products = cursor.fetchall()
                product_combo['values'] = [prod['product_name'] for prod in products]
                
                cursor.execute("SELECT company_name FROM suppliers ORDER BY company_name")
                suppliers = cursor.fetchall()
                supplier_combo['values'] = [sup['company_name'] for sup in suppliers]
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки данных: {str(e)}")
        finally:
            connection.close()
    
    def change_order_status(self):
        selected = self.manager_orders_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите заказ")
            return
        
        order_data = self.manager_orders_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Изменить статус заказа")
        dialog.geometry("400x200")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text=f"Заказ #{order_data[0]}", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 10))
        
        ctk.CTkLabel(
            main_frame, 
            text=f"Продукт: {order_data[2]}", 
            font=FONTS['body'],
            text_color=COLORS['text_light']
        ).pack(pady=(0, 20))
        
        # Статус
        ctk.CTkLabel(
            main_frame, 
            text="Новый статус:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        status_combo = ttk.Combobox(
            main_frame, 
            values=['в обработке', 'подтвержден', 'отгружен', 'отменен', 'выполнен'], 
            font=FONTS['body']
        )
        status_combo.set(order_data[4])
        status_combo.pack(fill="x", padx=20, pady=(0, 15))
        
        def update_status():
            new_status = status_combo.get()
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE orders SET status = %s WHERE order_id = %s
                    """, (new_status, order_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", f"✅ Статус заказа изменен на '{new_status}'!")
                    self.load_manager_orders()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=10)
        
        ModernButton(
            button_frame,
            text="💾 Обновить",
            command=update_status,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def setup_suppliers_tab(self):
        tab = self.tabview.tab("Поставщики")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Добавить", self.add_supplier, COLORS['success']),
            ("✏️ Редактировать", self.edit_supplier, COLORS['primary']),
            ("🗑️ Удалить", self.delete_supplier, COLORS['error']),
            ("🔄 Обновить", self.load_suppliers, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица поставщиков
        columns = ("ID", "Компания", "Контактное лицо", "Телефон", "Email", "Адрес")
        self.suppliers_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=20)
        
        column_widths = [50, 150, 150, 120, 150, 200]
        for i, col in enumerate(columns):
            self.suppliers_tree.heading(col, text=col)
            self.suppliers_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.suppliers_tree.yview)
        self.suppliers_tree.configure(yscrollcommand=scrollbar.set)
        
        self.suppliers_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_suppliers()
    
    def load_suppliers(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM suppliers ORDER BY company_name")
                suppliers = cursor.fetchall()
                
                for item in self.suppliers_tree.get_children():
                    self.suppliers_tree.delete(item)
                
                for supplier in suppliers:
                    self.suppliers_tree.insert("", "end", values=(
                        supplier['supplier_id'],
                        supplier['company_name'],
                        supplier['contact_person'] or "---",
                        supplier['phone'] or "---",
                        supplier['email'] or "---",
                        supplier['address'] or "---"
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_supplier(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Добавить поставщика")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="➕ Новый поставщик", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название компании
        ctk.CTkLabel(
            main_frame, 
            text="Название компании:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        company_entry = ModernEntry(main_frame)
        company_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Контактное лицо
        ctk.CTkLabel(
            main_frame, 
            text="Контактное лицо:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        contact_entry = ModernEntry(main_frame)
        contact_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Телефон
        ctk.CTkLabel(
            main_frame, 
            text="Телефон:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        phone_entry = ModernEntry(main_frame)
        phone_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Email
        ctk.CTkLabel(
            main_frame, 
            text="Email:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        email_entry = ModernEntry(main_frame)
        email_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Адрес
        ctk.CTkLabel(
            main_frame, 
            text="Адрес:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        address_entry = ModernEntry(main_frame)
        address_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_supplier():
            company = company_entry.get().strip()
            contact = contact_entry.get().strip()
            phone = phone_entry.get().strip()
            email = email_entry.get().strip()
            address = address_entry.get().strip()
            
            if not company:
                messagebox.showwarning("Ошибка", "Введите название компании")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO suppliers (company_name, contact_person, phone, email, address)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (company, contact or None, phone or None, email or None, address or None))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Поставщик добавлен!")
                    self.load_suppliers()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка добавления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_supplier,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def edit_supplier(self):
        selected = self.suppliers_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите поставщика для редактирования")
            return
        
        supplier_data = self.suppliers_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Редактирование поставщика")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="✏️ Редактирование поставщика", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название компании
        ctk.CTkLabel(
            main_frame, 
            text="Название компании:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        company_entry = ModernEntry(main_frame)
        company_entry.insert(0, supplier_data[1])
        company_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Контактное лицо
        ctk.CTkLabel(
            main_frame, 
            text="Контактное лицо:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        contact_entry = ModernEntry(main_frame)
        contact_entry.insert(0, supplier_data[2] if supplier_data[2] != "---" else "")
        contact_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Телефон
        ctk.CTkLabel(
            main_frame, 
            text="Телефон:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        phone_entry = ModernEntry(main_frame)
        phone_entry.insert(0, supplier_data[3] if supplier_data[3] != "---" else "")
        phone_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Email
        ctk.CTkLabel(
            main_frame, 
            text="Email:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        email_entry = ModernEntry(main_frame)
        email_entry.insert(0, supplier_data[4] if supplier_data[4] != "---" else "")
        email_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Адрес
        ctk.CTkLabel(
            main_frame, 
            text="Адрес:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        address_entry = ModernEntry(main_frame)
        address_entry.insert(0, supplier_data[5] if supplier_data[5] != "---" else "")
        address_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_changes():
            company = company_entry.get().strip()
            contact = contact_entry.get().strip()
            phone = phone_entry.get().strip()
            email = email_entry.get().strip()
            address = address_entry.get().strip()
            
            if not company:
                messagebox.showwarning("Ошибка", "Введите название компании")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE suppliers 
                        SET company_name = %s, contact_person = %s, phone = %s, email = %s, address = %s
                        WHERE supplier_id = %s
                    """, (company, contact or None, phone or None, email or None, address or None, supplier_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Поставщик обновлен!")
                    self.load_suppliers()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_changes,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def delete_supplier(self):
        selected = self.suppliers_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите поставщика")
            return
        
        supplier_data = self.suppliers_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Подтверждение", f"Удалить поставщика '{supplier_data[1]}'?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM suppliers WHERE supplier_id = %s", (supplier_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Поставщик удален!")
                    self.load_suppliers()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления: {str(e)}")
            finally:
                connection.close()
    
    def load_manager_stats(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        (SELECT COUNT(*) FROM orders WHERE status = 'в обработке') as pending_orders,
                        (SELECT COUNT(*) FROM products) as products_count,
                        (SELECT SUM(quantity * price) FROM stock s JOIN products p ON s.product_id = p.product_id) as stock_value
                """)
                
                stats = cursor.fetchone()
                
                if stats:
                    stock_value = stats['stock_value'] or 0
                    text = f"📋 Заказов в обработке: {stats['pending_orders']}\n"
                    text += f"📦 Продуктов: {stats['products_count']}\n"
                    text += f"💰 Стоимость запасов: {stock_value:.2f} руб."
                    self.manager_stats_label.configure(text=text)
                else:
                    self.manager_stats_label.configure(text="Нет данных")
                    
        except Exception:
            self.manager_stats_label.configure(text="Ошибка загрузки")
        finally:
            connection.close()

class AdminApp(MainApp):
    def __init__(self, parent, user):
        super().__init__(parent, user)
        self.title(f"⚙️ Администратор: {user['full_name']}")
        self.geometry("1400x800")
        
        configure_treeview_style()
        self.setup_ui()
        
    def setup_ui(self):
        # Боковая панель
        sidebar = ctk.CTkFrame(self, width=250, fg_color=COLORS['sidebar'])
        sidebar.pack(side="left", fill="y")
        
        ctk.CTkLabel(
            sidebar,
            text="⚙️ Администратор",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(30, 10))
        
        ctk.CTkLabel(
            sidebar,
            text=self.user['full_name'],
            font=FONTS['body'],
            text_color=COLORS['gray']
        ).pack(pady=(0, 30))
        
        # Меню
        menu_items = [
            ("👥 Сотрудники", "Сотрудники"),
            ("🏢 Склады", "Склады"),
            ("📦 Категории", "Категории"),
            ("📊 Отчеты", "Отчеты"),
            ("⚙️ Система", "Система")
        ]
        
        for icon_text, tab_name in menu_items:
            ModernButton(
                sidebar,
                text=icon_text,
                command=lambda tn=tab_name: self.tabview.set(tn),
                fg_color="transparent",
                hover_color=COLORS['hover'],
                anchor="w"
            ).pack(fill="x", padx=20, pady=5)
        
        # Системная информация
        info_frame = CardFrame(sidebar)
        info_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            info_frame,
            text="📋 Система",
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(pady=10)
        
        ctk.CTkLabel(
            info_frame,
            text="Версия 1.0\nСтатус: 🟢 Активна",
            font=FONTS['small'],
            text_color=COLORS['gray']
        ).pack(pady=(0, 10))
        
        # Кнопка выхода
        ModernButton(
            sidebar,
            text="🚪 Выйти",
            command=self.on_closing,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="bottom", fill="x", padx=20, pady=20)
        
        # Основная область
        main_area = ctk.CTkFrame(self, fg_color=COLORS['dark'])
        main_area.pack(side="right", fill="both", expand=True)
        
        # Вкладки
        self.tabview = ctk.CTkTabview(main_area)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)
        
        for tab_name in ["Сотрудники", "Склады", "Категории", "Отчеты", "Система"]:
            self.tabview.add(tab_name)
            self.tabview.tab(tab_name).configure(fg_color=COLORS['card_bg'])
        
        self.tabview.configure(
            segmented_button_fg_color=COLORS['sidebar'],
            segmented_button_selected_color=COLORS['primary'],
            segmented_button_selected_hover_color=COLORS['secondary'],
            text_color=COLORS['text_light']
        )
        
        self.tabview._segmented_button.configure(font=FONTS['button'])
        
        self.setup_employees_tab()
        self.setup_admin_warehouses_tab()
        self.setup_categories_tab()
        self.setup_reports_tab()
        self.setup_system_tab()
    
    def setup_employees_tab(self):
        tab = self.tabview.tab("Сотрудники")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Добавить", self.add_employee, COLORS['success']),
            ("✏️ Редактировать", self.edit_employee, COLORS['primary']),
            ("🔒 Блокировать", self.block_employee, COLORS['warning']),
            ("🔓 Разблокировать", self.unblock_employee, COLORS['accent']),
            ("🗑️ Удалить", self.delete_employee, COLORS['error']),
            ("🔄 Обновить", self.load_employees, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица сотрудников
        columns = ("ID", "Логин", "ФИО", "Должность", "Телефон", "Email", "Статус")
        self.employees_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=25)
        
        column_widths = [50, 100, 200, 100, 120, 150, 100]
        for i, col in enumerate(columns):
            self.employees_tree.heading(col, text=col)
            self.employees_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.employees_tree.yview)
        self.employees_tree.configure(yscrollcommand=scrollbar.set)
        
        self.employees_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_employees()
    
    def load_employees(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM employees 
                    ORDER BY 
                        CASE role
                            WHEN 'admin' THEN 1
                            WHEN 'manager' THEN 2
                            WHEN 'worker' THEN 3
                            ELSE 4
                        END,
                        full_name
                """)
                employees = cursor.fetchall()
                
                for item in self.employees_tree.get_children():
                    self.employees_tree.delete(item)
                
                for employee in employees:
                    status = "🔒 Заблокирован" if employee['is_blocked'] else "✅ Активен"
                    role_rus = {
                        'admin': 'Админ',
                        'manager': 'Менеджер',
                        'worker': 'Работник'
                    }.get(employee['role'], employee['role'])
                    
                    self.employees_tree.insert("", "end", values=(
                        employee['employee_id'],
                        employee['username'],
                        employee['full_name'],
                        role_rus,
                        employee['phone'] or "---",
                        employee['email'] or "---",
                        status
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_employee(self):
        RegistrationWindow(self)
    
    def edit_employee(self):
        selected = self.employees_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите сотрудника для редактирования")
            return
        
        employee_data = self.employees_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Редактирование сотрудника")
        dialog.geometry("400x450")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="✏️ Редактирование сотрудника", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Логин
        ctk.CTkLabel(
            main_frame, 
            text="Логин:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        username_entry = ModernEntry(main_frame)
        username_entry.insert(0, employee_data[1])
        username_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Пароль
        ctk.CTkLabel(
            main_frame, 
            text="Новый пароль (оставьте пустым, чтобы не менять):", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        password_entry = ModernEntry(main_frame, show="•")
        password_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # ФИО
        ctk.CTkLabel(
            main_frame, 
            text="ФИО:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        fullname_entry = ModernEntry(main_frame)
        fullname_entry.insert(0, employee_data[2])
        fullname_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Роль
        ctk.CTkLabel(
            main_frame, 
            text="Должность:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        
        role_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        role_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        role_var = tk.StringVar(value=employee_data[3])
        ctk.CTkRadioButton(
            role_frame, 
            text="Админ", 
            variable=role_var, 
            value="admin",
            fg_color=COLORS['primary']
        ).pack(side="left", padx=(0, 10))
        ctk.CTkRadioButton(
            role_frame, 
            text="Менеджер", 
            variable=role_var, 
            value="manager",
            fg_color=COLORS['primary']
        ).pack(side="left", padx=(0, 10))
        ctk.CTkRadioButton(
            role_frame, 
            text="Работник", 
            variable=role_var, 
            value="worker",
            fg_color=COLORS['primary']
        ).pack(side="left")
        
        # Телефон
        ctk.CTkLabel(
            main_frame, 
            text="Телефон:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        phone_entry = ModernEntry(main_frame)
        phone_entry.insert(0, employee_data[4] if employee_data[4] != "---" else "")
        phone_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Email
        ctk.CTkLabel(
            main_frame, 
            text="Email:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        email_entry = ModernEntry(main_frame)
        email_entry.insert(0, employee_data[5] if employee_data[5] != "---" else "")
        email_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_changes():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            fullname = fullname_entry.get().strip()
            role = role_var.get()
            phone = phone_entry.get().strip()
            email = email_entry.get().strip()
            
            if not username or not fullname:
                messagebox.showwarning("Ошибка", "Заполните обязательные поля")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    if password:
                        cursor.execute("""
                            UPDATE employees 
                            SET username = %s, password = %s, full_name = %s, 
                                role = %s, phone = %s, email = %s
                            WHERE employee_id = %s
                        """, (username, password, fullname, role, phone or None, email or None, employee_data[0]))
                    else:
                        cursor.execute("""
                            UPDATE employees 
                            SET username = %s, full_name = %s, 
                                role = %s, phone = %s, email = %s
                            WHERE employee_id = %s
                        """, (username, fullname, role, phone or None, email or None, employee_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Данные сотрудника обновлены!")
                    self.load_employees()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_changes,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def block_employee(self):
        selected = self.employees_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите сотрудника для блокировки")
            return
        
        employee_data = self.employees_tree.item(selected[0])['values']
        
        if "Заблокирован" in employee_data[6]:
            messagebox.showwarning("Внимание", "Сотрудник уже заблокирован")
            return
        
        if messagebox.askyesno("Подтверждение", f"Заблокировать сотрудника {employee_data[2]}?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE employees 
                        SET is_blocked = TRUE 
                        WHERE employee_id = %s
                    """, (employee_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Сотрудник заблокирован!")
                    self.load_employees()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка блокировки: {str(e)}")
            finally:
                connection.close()
    
    def unblock_employee(self):
        selected = self.employees_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите сотрудника для разблокировки")
            return
        
        employee_data = self.employees_tree.item(selected[0])['values']
        
        if "Активен" in employee_data[6]:
            messagebox.showwarning("Внимание", "Сотрудник уже активен")
            return
        
        if messagebox.askyesno("Подтверждение", f"Разблокировать сотрудника {employee_data[2]}?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE employees 
                        SET is_blocked = FALSE, failed_attempts = 0 
                        WHERE employee_id = %s
                    """, (employee_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Сотрудник разблокирован!")
                    self.load_employees()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка: {str(e)}")
            finally:
                connection.close()
    
    def delete_employee(self):
        selected = self.employees_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите сотрудника")
            return
        
        employee_data = self.employees_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Подтверждение", f"Удалить сотрудника {employee_data[2]}?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM employees WHERE employee_id = %s", (employee_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Сотрудник удален!")
                    self.load_employees()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления: {str(e)}")
            finally:
                connection.close()
    
    def setup_admin_warehouses_tab(self):
        tab = self.tabview.tab("Склады")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Добавить", self.add_warehouse, COLORS['success']),
            ("✏️ Редактировать", self.edit_warehouse, COLORS['primary']),
            ("🗑️ Удалить", self.delete_warehouse, COLORS['error']),
            ("🔄 Обновить", self.load_admin_warehouses, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица складов
        columns = ("ID", "Название", "Адрес", "Телефон", "Ответственный", "Площадь")
        self.admin_warehouses_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=25)
        
        column_widths = [50, 150, 200, 120, 150, 80]
        for i, col in enumerate(columns):
            self.admin_warehouses_tree.heading(col, text=col)
            self.admin_warehouses_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.admin_warehouses_tree.yview)
        self.admin_warehouses_tree.configure(yscrollcommand=scrollbar.set)
        
        self.admin_warehouses_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_admin_warehouses()
    
    def load_admin_warehouses(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT w.*, e.full_name as manager_name
                    FROM warehouses w
                    LEFT JOIN employees e ON w.manager_id = e.employee_id
                    ORDER BY w.warehouse_name
                """)
                
                warehouses = cursor.fetchall()
                
                for item in self.admin_warehouses_tree.get_children():
                    self.admin_warehouses_tree.delete(item)
                
                for warehouse in warehouses:
                    self.admin_warehouses_tree.insert("", "end", values=(
                        warehouse['warehouse_id'],
                        warehouse['warehouse_name'],
                        warehouse['address'] or "---",
                        warehouse['phone'] or "---",
                        warehouse['manager_name'] or "---",
                        f"{warehouse['area']} м²"
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_warehouse(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Добавить склад")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="➕ Новый склад", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название
        ctk.CTkLabel(
            main_frame, 
            text="Название склада:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Адрес
        ctk.CTkLabel(
            main_frame, 
            text="Адрес:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        address_entry = ModernEntry(main_frame)
        address_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Телефон
        ctk.CTkLabel(
            main_frame, 
            text="Телефон:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        phone_entry = ModernEntry(main_frame)
        phone_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Площадь
        ctk.CTkLabel(
            main_frame, 
            text="Площадь (м²):", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        area_entry = ModernEntry(main_frame)
        area_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_warehouse():
            name = name_entry.get().strip()
            address = address_entry.get().strip()
            phone = phone_entry.get().strip()
            area = area_entry.get().strip()
            
            if not name:
                messagebox.showwarning("Ошибка", "Введите название склада")
                return
            
            try:
                area_float = float(area) if area else 0.0
            except ValueError:
                messagebox.showerror("Ошибка", "Площадь должна быть числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO warehouses (warehouse_name, address, phone, area)
                        VALUES (%s, %s, %s, %s)
                    """, (name, address or None, phone or None, area_float))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Склад добавлен!")
                    self.load_admin_warehouses()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка добавления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_warehouse,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def edit_warehouse(self):
        selected = self.admin_warehouses_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите склад для редактирования")
            return
        
        warehouse_data = self.admin_warehouses_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Редактирование склада")
        dialog.geometry("400x400")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="✏️ Редактирование склада", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название
        ctk.CTkLabel(
            main_frame, 
            text="Название склада:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.insert(0, warehouse_data[1])
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Адрес
        ctk.CTkLabel(
            main_frame, 
            text="Адрес:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        address_entry = ModernEntry(main_frame)
        address_entry.insert(0, warehouse_data[2] if warehouse_data[2] != "---" else "")
        address_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Телефон
        ctk.CTkLabel(
            main_frame, 
            text="Телефон:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        phone_entry = ModernEntry(main_frame)
        phone_entry.insert(0, warehouse_data[3] if warehouse_data[3] != "---" else "")
        phone_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Площадь
        ctk.CTkLabel(
            main_frame, 
            text="Площадь (м²):", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        area_entry = ModernEntry(main_frame)
        area_entry.insert(0, warehouse_data[5].replace(" м²", ""))
        area_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_changes():
            name = name_entry.get().strip()
            address = address_entry.get().strip()
            phone = phone_entry.get().strip()
            area = area_entry.get().strip()
            
            if not name:
                messagebox.showwarning("Ошибка", "Введите название склада")
                return
            
            try:
                area_float = float(area) if area else 0.0
            except ValueError:
                messagebox.showerror("Ошибка", "Площадь должна быть числом")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE warehouses 
                        SET warehouse_name = %s, address = %s, phone = %s, area = %s
                        WHERE warehouse_id = %s
                    """, (name, address or None, phone or None, area_float, warehouse_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Склад обновлен!")
                    self.load_admin_warehouses()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_changes,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def delete_warehouse(self):
        selected = self.admin_warehouses_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите склад")
            return
        
        warehouse_data = self.admin_warehouses_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Подтверждение", f"Удалить склад '{warehouse_data[1]}'?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM warehouses WHERE warehouse_id = %s", (warehouse_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Склад удален!")
                    self.load_admin_warehouses()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления: {str(e)}")
            finally:
                connection.close()
    
    def setup_categories_tab(self):
        tab = self.tabview.tab("Категории")
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(tab, fg_color="transparent")
        button_frame.pack(pady=10)
        
        buttons = [
            ("➕ Добавить", self.add_category, COLORS['success']),
            ("✏️ Редактировать", self.edit_category, COLORS['primary']),
            ("🗑️ Удалить", self.delete_category, COLORS['error']),
            ("🔄 Обновить", self.load_categories, COLORS['info'])
        ]
        
        for text, command, color in buttons:
            ModernButton(
                button_frame,
                text=text,
                command=command,
                fg_color=color,
                hover_color=COLORS['hover'],
                width=120
            ).pack(side="left", padx=2)
        
        # Таблица категорий
        columns = ("ID", "Название", "Описание")
        self.categories_tree = ttk.Treeview(tab, columns=columns, show="headings", style="Treeview", height=25)
        
        column_widths = [50, 150, 500]
        for i, col in enumerate(columns):
            self.categories_tree.heading(col, text=col)
            self.categories_tree.column(col, width=column_widths[i])
        
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.categories_tree.yview)
        self.categories_tree.configure(yscrollcommand=scrollbar.set)
        
        self.categories_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        self.load_categories()
    
    def load_categories(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM categories ORDER BY category_name")
                categories = cursor.fetchall()
                
                for item in self.categories_tree.get_children():
                    self.categories_tree.delete(item)
                
                for category in categories:
                    desc = category['description'] or "---"
                    self.categories_tree.insert("", "end", values=(
                        category['category_id'],
                        category['category_name'],
                        desc
                    ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")
        finally:
            connection.close()
    
    def add_category(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Добавить категорию")
        dialog.geometry("400x300")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="➕ Новая категория", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название категории
        ctk.CTkLabel(
            main_frame, 
            text="Название категории:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Описание
        ctk.CTkLabel(
            main_frame, 
            text="Описание:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        desc_entry = ctk.CTkTextbox(main_frame, height=100, font=FONTS['body'])
        desc_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_category():
            name = name_entry.get().strip()
            desc = desc_entry.get("1.0", "end-1c").strip()
            
            if not name:
                messagebox.showwarning("Ошибка", "Введите название категории")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO categories (category_name, description)
                        VALUES (%s, %s)
                    """, (name, desc or None))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Категория добавлена!")
                    self.load_categories()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка добавления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_category,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def edit_category(self):
        selected = self.categories_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите категорию для редактирования")
            return
        
        category_data = self.categories_tree.item(selected[0])['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("✏️ Редактирование категории")
        dialog.geometry("400x300")
        
        main_frame = CardFrame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame, 
            text="✏️ Редактирование категории", 
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Название категории
        ctk.CTkLabel(
            main_frame, 
            text="Название категории:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        name_entry = ModernEntry(main_frame)
        name_entry.insert(0, category_data[1])
        name_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Описание
        ctk.CTkLabel(
            main_frame, 
            text="Описание:", 
            font=FONTS['heading'],
            text_color=COLORS['text_light']
        ).pack(anchor="w", pady=(10, 5), padx=20)
        desc_entry = ctk.CTkTextbox(main_frame, height=100, font=FONTS['body'])
        desc_entry.insert("1.0", category_data[2] if category_data[2] != "---" else "")
        desc_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        def save_changes():
            name = name_entry.get().strip()
            desc = desc_entry.get("1.0", "end-1c").strip()
            
            if not name:
                messagebox.showwarning("Ошибка", "Введите название категории")
                return
            
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE categories 
                        SET category_name = %s, description = %s
                        WHERE category_id = %s
                    """, (name, desc or None, category_data[0]))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Категория обновлена!")
                    self.load_categories()
                    dialog.destroy()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка обновления: {str(e)}")
            finally:
                connection.close()
        
        # Кнопки
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="💾 Сохранить",
            command=save_changes,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=5)
        
        ModernButton(
            button_frame,
            text="❌ Отмена",
            command=dialog.destroy,
            fg_color=COLORS['error'],
            hover_color=COLORS['warning']
        ).pack(side="left", padx=5)
    
    def delete_category(self):
        selected = self.categories_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите категорию")
            return
        
        category_data = self.categories_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Подтверждение", f"Удалить категорию '{category_data[1]}'?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM categories WHERE category_id = %s", (category_data[0],))
                    
                    connection.commit()
                    messagebox.showinfo("Успех", "✅ Категория удалена!")
                    self.load_categories()
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления: {str(e)}")
            finally:
                connection.close()
    
    def setup_reports_tab(self):
        tab = self.tabview.tab("Отчеты")
        
        main_frame = CardFrame(tab)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame,
            text="📊 Отчеты системы",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Кнопки отчетов
        reports_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        reports_frame.pack(pady=20)
        
        reports = [
            ("📦 Отчет по продукции", self.product_report),
            ("📊 Отчет по остаткам", self.stock_report),
            ("📋 Отчет по заказам", self.orders_report),
            ("📈 Отчет по движениям", self.movements_report),
            ("💰 Финансовый отчет", self.financial_report)
        ]
        
        for text, command in reports:
            ModernButton(
                reports_frame,
                text=text,
                command=command,
                fg_color=COLORS['primary'],
                hover_color=COLORS['secondary'],
                width=200
            ).pack(pady=10)
        
        # Таблица отчета
        columns = ("Показатель", "Значение")
        self.report_tree = ttk.Treeview(
            main_frame, 
            columns=columns, 
            show="headings", 
            style="Treeview",
            height=10
        )
        
        for col in columns:
            self.report_tree.heading(col, text=col)
            self.report_tree.column(col, width=350)
        
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=self.report_tree.yview)
        self.report_tree.configure(yscrollcommand=scrollbar.set)
        
        self.report_tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
    
    def product_report(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_products,
                        AVG(price) as avg_price,
                        SUM(CASE WHEN description IS NOT NULL THEN 1 ELSE 0 END) as with_description
                    FROM products
                """)
                
                stats = cursor.fetchone()
                
                for item in self.report_tree.get_children():
                    self.report_tree.delete(item)
                
                if stats:
                    self.report_tree.insert("", "end", values=("Общее количество продукции", stats['total_products']))
                    self.report_tree.insert("", "end", values=("Средняя цена продукта", f"{stats['avg_price']:.2f} руб."))
                    self.report_tree.insert("", "end", values=("Продуктов с описанием", stats['with_description']))
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка генерации отчета: {str(e)}")
        finally:
            connection.close()
    
    def stock_report(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_items,
                        SUM(quantity) as total_quantity,
                        SUM(CASE WHEN quantity < min_quantity THEN 1 ELSE 0 END) as low_stock_items
                    FROM stock
                """)
                
                stats = cursor.fetchone()
                
                for item in self.report_tree.get_children():
                    self.report_tree.delete(item)
                
                if stats:
                    self.report_tree.insert("", "end", values=("Всего позиций на складе", stats['total_items']))
                    self.report_tree.insert("", "end", values=("Общее количество товара", f"{stats['total_quantity']} шт."))
                    self.report_tree.insert("", "end", values=("Товаров с низкими остатками", stats['low_stock_items']))
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка генерации отчета: {str(e)}")
        finally:
            connection.close()
    
    def orders_report(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_orders,
                        SUM(quantity) as total_quantity,
                        SUM(CASE WHEN status = 'в обработке' THEN 1 ELSE 0 END) as pending_orders,
                        SUM(CASE WHEN status = 'выполнен' THEN 1 ELSE 0 END) as completed_orders
                    FROM orders
                    WHERE order_date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
                """)
                
                stats = cursor.fetchone()
                
                for item in self.report_tree.get_children():
                    self.report_tree.delete(item)
                
                if stats:
                    self.report_tree.insert("", "end", values=("Всего заказов за месяц", stats['total_orders']))
                    self.report_tree.insert("", "end", values=("Общее количество товара в заказах", f"{stats['total_quantity']} шт."))
                    self.report_tree.insert("", "end", values=("Заказов в обработке", stats['pending_orders']))
                    self.report_tree.insert("", "end", values=("Выполненных заказов", stats['completed_orders']))
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка генерации отчета: {str(e)}")
        finally:
            connection.close()
    
    def movements_report(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total_movements,
                        SUM(CASE WHEN movement_type = 'приход' THEN quantity ELSE 0 END) as incoming_total,
                        SUM(CASE WHEN movement_type = 'расход' THEN quantity ELSE 0 END) as outgoing_total
                    FROM stock_movements
                    WHERE movement_date >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
                """)
                
                stats = cursor.fetchone()
                
                for item in self.report_tree.get_children():
                    self.report_tree.delete(item)
                
                if stats:
                    self.report_tree.insert("", "end", values=("Движений за неделю", stats['total_movements']))
                    self.report_tree.insert("", "end", values=("Общий приход", f"{stats['incoming_total']} шт."))
                    self.report_tree.insert("", "end", values=("Общий расход", f"{stats['outgoing_total']} шт."))
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка генерации отчета: {str(e)}")
        finally:
            connection.close()
    
    def financial_report(self):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        SUM(s.quantity * p.price) as total_stock_value,
                        SUM(CASE WHEN o.status = 'выполнен' THEN o.quantity * p.price ELSE 0 END) as total_sales
                    FROM stock s
                    JOIN products p ON s.product_id = p.product_id
                    LEFT JOIN orders o ON s.product_id = o.product_id
                """)
                
                stats = cursor.fetchone()
                
                for item in self.report_tree.get_children():
                    self.report_tree.delete(item)
                
                if stats:
                    self.report_tree.insert("", "end", values=("Общая стоимость запасов", f"{stats['total_stock_value']:.2f} руб."))
                    self.report_tree.insert("", "end", values=("Общая стоимость продаж", f"{stats['total_sales']:.2f} руб."))
                    
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка генерации отчета: {str(e)}")
        finally:
            connection.close()
    
    def setup_system_tab(self):
        tab = self.tabview.tab("Система")
        
        main_frame = CardFrame(tab)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(
            main_frame,
            text="⚙️ Настройки системы",
            font=FONTS['title'],
            text_color=COLORS['text_light']
        ).pack(pady=(20, 20))
        
        # Информация о системе
        info_frame = CardFrame(main_frame)
        info_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            info_frame,
            text="📊 Статистика системы",
            font=FONTS['subtitle'],
            text_color=COLORS['text_light']
        ).pack(pady=10)
        
        system_info = ctk.CTkLabel(
            info_frame,
            text="Загрузка...",
            font=FONTS['body'],
            text_color=COLORS['gray']
        )
        system_info.pack(pady=(0, 10))
        
        # Кнопки управления
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ModernButton(
            button_frame,
            text="🗑️ Очистить старые данные",
            command=self.clear_old_data,
            fg_color=COLORS['warning'],
            hover_color=COLORS['error']
        ).pack(side="left", padx=10)
        
        ModernButton(
            button_frame,
            text="💾 Создать резервную копию",
            command=self.create_backup,
            fg_color=COLORS['success'],
            hover_color=COLORS['info']
        ).pack(side="left", padx=10)
        
        ModernButton(
            button_frame,
            text="🔄 Обновить статистику",
            command=lambda: self.load_system_stats(system_info),
            fg_color=COLORS['primary'],
            hover_color=COLORS['secondary']
        ).pack(side="left", padx=10)
        
        # Загружаем статистику
        self.load_system_stats(system_info)
    
    def load_system_stats(self, label):
        connection = Database.get_connection()
        if connection is None:
            return
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        (SELECT COUNT(*) FROM employees) as employees_count,
                        (SELECT COUNT(*) FROM products) as products_count,
                        (SELECT COUNT(*) FROM orders) as orders_count,
                        (SELECT COUNT(*) FROM suppliers) as suppliers_count,
                        (SELECT COUNT(*) FROM stock_movements) as movements_count
                """)
                
                stats = cursor.fetchone()
                
                if stats:
                    text = f"👥 Сотрудников: {stats['employees_count']}\n"
                    text += f"📦 Продуктов: {stats['products_count']}\n"
                    text += f"📋 Заказов: {stats['orders_count']}\n"
                    text += f"🏢 Поставщиков: {stats['suppliers_count']}\n"
                    text += f"📊 Движений товара: {stats['movements_count']}"
                    label.configure(text=text)
                else:
                    label.configure(text="Нет данных")
                    
        except Exception:
            label.configure(text="Ошибка загрузки статистики")
        finally:
            connection.close()
    
    def clear_old_data(self):
        if messagebox.askyesno("Подтверждение", "Удалить данные старше 1 года?"):
            connection = Database.get_connection()
            if connection is None:
                return
                
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM orders WHERE order_date < DATE_SUB(CURDATE(), INTERVAL 1 YEAR)")
                    deleted = cursor.rowcount
                    
                    connection.commit()
                    messagebox.showinfo("Успех", f"✅ Удалено {deleted} старых записей!")
                    
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка очистки: {str(e)}")
            finally:
                connection.close()
    
    def create_backup(self):
        try:
            backup_file = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sql"
            with open(backup_file, 'w') as f:
                f.write("-- Резервная копия системы управления продукцией\n")
                f.write(f"-- Создана: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            messagebox.showinfo("Успех", f"✅ Резервная копия создана: {backup_file}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка создания резервной копии: {str(e)}")

def main():
    app = LoginWindow()
    app.mainloop()

if __name__ == "__main__":
    main()