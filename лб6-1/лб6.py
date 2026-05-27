import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
import sqlite3

class Database:
    def __init__(self, db_name='events.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()
    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                name TEXT NOT NULL
            )
        ''')
        self.conn.commit()
    def add_event(self, date_obj, name):
        date_str = date_obj.strftime("%Y-%m-%d")  # Формат для SQLite
        self.cursor.execute('INSERT INTO events (date, name) VALUES (?, ?)',
                            (date_str, name))
        self.conn.commit()
    def get_all_events(self):
        self.cursor.execute('SELECT id, date, name FROM events')
        events_data = self.cursor.fetchall()
        events = []
        for event_id, date_str, name in events_data:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
            events.append({
                'id': event_id,
                'name': name,
                'date': date_obj,
                'date_str': date_obj.strftime("%d.%m.%Y")
            })
        return events
    def get_events_by_month(self, year, month):
        month_str = f"{month:02d}"
        self.cursor.execute('''
            SELECT id, date, name FROM events 
            WHERE strftime('%Y', date) = ? AND strftime('%m', date) = ?
            ORDER BY date
        ''', (str(year), month_str))
        events_data = self.cursor.fetchall()
        events = []
        for event_id, date_str, name in events_data:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
            events.append({
                'id': event_id,
                'name': name,
                'date': date_obj,
                'date_str': date_obj.strftime("%d.%m.%Y")
            })
        return events
    def close(self):
        """Закрытие соединения с БД"""
        self.conn.close()


# Основное окно приложения
class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Календарь событий")
        self.root.geometry("1000x900")
        self.db = Database()
        # Заголовок
        tk.Label(root, text="Календарь событий",
                 font=("Arial", 16, "bold")).pack(pady=10)
        # Логотип
        try:
            self.logo = tk.PhotoImage(file="orig.png")
            logo_label = tk.Label(root, image=self.logo)
            logo_label.pack(pady=10)
        except:
            tk.Label(root, text="[Логотип]",
                     font=("Arial", 12), fg="gray").pack(pady=10)
        # Кнопки
        tk.Button(root, text="Добавить событие",
                  command=self.open_add_window,
                  width=40, height=2).pack(pady=10)
        tk.Button(root, text="Просмотр событий",
                  command=self.open_view_window,
                  width=40, height=2).pack(pady=10)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def open_add_window(self):
        AddEventWindow(self.root, self.db)

    def open_view_window(self):
        ViewEventsWindow(self.root, self.db)

    def on_closing(self):
        self.db.close()
        self.root.destroy()

# Окно добавления события
class AddEventWindow:
    def __init__(self, parent, db):
        self.window = tk.Toplevel(parent)
        self.window.title("Добавить событие")
        self.window.geometry("350x200")
        self.db = db
        # Название события
        tk.Label(self.window, text="Название события:").pack(pady=5)
        self.name_entry = tk.Entry(self.window, width=30)
        self.name_entry.pack(pady=5)
        # Дата события
        tk.Label(self.window, text="Дата события (ДД.ММ.ГГГГ):").pack(pady=5)
        self.date_entry = tk.Entry(self.window, width=30)
        self.date_entry.pack(pady=5)
        # Подсказка
        today = date.today().strftime("%d.%m.%Y")
        tk.Label(self.window, text=f"Пример: {today}", fg="gray").pack()
        # Кнопка сохранения
        tk.Button(self.window, text="Сохранить",
                  command=self.save_event, width=15).pack(pady=20)
    def save_event(self):
        event_name = self.name_entry.get()
        event_date = self.date_entry.get()
        if not event_name or not event_date:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return
        try:
            try:
                date_obj = datetime.strptime(event_date, "%d.%m.%Y").date()
            except:
                date_obj = datetime.strptime(event_date, "%Y-%m-%d").date()
            # Добавление события в БД
            self.db.add_event(date_obj, event_name)
            messagebox.showinfo("Успешно!", "Событие добавлено в базу данных!")
            self.window.destroy()
        except ValueError:
            messagebox.showerror("Ошибка!", "Неверный формат даты.")

# Окно просмотра событий
class ViewEventsWindow:
    def __init__(self, parent, db):
        self.window = tk.Toplevel(parent)
        self.window.title("Просмотр событий")
        self.window.geometry("700x500")
        self.db = db
        # Текущая дата (вверху)
        frame_a = tk.Frame(self.window, bd=2, relief=tk.RAISED)
        frame_a.pack(fill=tk.X, padx=10, pady=5)
        today = date.today()
        today_str = today.strftime("%d.%m.%Y")
        weekday = self.get_weekday(today.weekday())
        tk.Label(frame_a, text=f"Сегодня: {today_str}, {weekday}",
                 font=("Arial", 12, "bold")).pack(pady=5)
        main_frame = tk.Frame(self.window)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        # Выбор даты (левая часть)
        frame_b = tk.Frame(main_frame, bd=2, relief=tk.SUNKEN)
        frame_b.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        tk.Label(frame_b, text="Выберите период:",
                 font=("Arial", 11, "bold")).pack(pady=10)
        # Год
        tk.Label(frame_b, text="Год:").pack(anchor=tk.W, pady=5)
        self.year_var = tk.StringVar(value=str(today.year))
        tk.Entry(frame_b, textvariable=self.year_var, width=10).pack(pady=5)
        # Месяц
        tk.Label(frame_b, text="Месяц:").pack(anchor=tk.W, pady=5)
        self.month_var = tk.StringVar()
        months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
                  "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
        month_box = ttk.Combobox(frame_b, textvariable=self.month_var,
                                 values=months, state="readonly", width=12)
        month_box.pack(pady=5)
        month_box.current(today.month - 1)
        # Кнопка просмотра
        tk.Button(frame_b, text="Показать события",
                  command=self.show_events, width=15).pack(pady=20)
        # События (правая часть)
        frame_c = tk.Frame(main_frame, bd=2, relief=tk.SUNKEN)
        frame_c.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        # Прокручиваемая область для событий
        self.text_area = tk.Text(frame_c, wrap=tk.WORD, font=("Arial", 10))
        scrollbar = tk.Scrollbar(frame_c, command=self.text_area.yview)
        self.text_area.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_area.pack(fill=tk.BOTH, expand=True)
        # Кнопки (внизу)
        frame_d = tk.Frame(self.window)
        frame_d.pack(fill=tk.X, padx=10, pady=10)
        tk.Button(frame_d, text="Назад",
                  command=self.window.destroy, width=15).pack(side=tk.RIGHT, padx=5)
        # Автоматически показываем события текущего месяца
        self.show_events()

    def get_weekday(self, weekday_num):
        days = ["Понедельник", "Вторник", "Среда", "Четверг",
                "Пятница", "Суббота", "Воскресенье"]
        return days[weekday_num]

    def calculate_days(self, event_date):
        today = date.today()
        delta = (event_date - today).days
        if delta > 0:
            return f"через {delta} дней"
        elif delta < 0:
            return f"{abs(delta)} дней назад"
        else:
            return "сегодня"
    def show_events(self):
        self.text_area.delete(1.0, tk.END)
        try:
            year = int(self.year_var.get())
            month_num = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
                         "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь",
                         "Декабрь"].index(self.month_var.get()) + 1
        except:
            messagebox.showerror("Ошибка", "Введите корректный год")
            return
        # Получаем события из БД
        month_events = self.db.get_events_by_month(year, month_num)
        # Показ событий
        if not month_events:
            self.text_area.insert(tk.END, f"\n  Событий на {self.month_var.get()} {year} не найдено\n")
        else:
            self.text_area.insert(tk.END, f"\n  События на {self.month_var.get()} {year}:\n")
            self.text_area.insert(tk.END, "-" * 50 + "\n\n")
            for event in month_events:
                weekday = self.get_weekday(event['date'].weekday())
                days_diff = self.calculate_days(event['date'])
                today_mark = " [СЕГОДНЯ!]" if days_diff == "сегодня" else ""
                self.text_area.insert(tk.END,
                                      f"📌 {event['name']}\n"
                                      f"   ID: {event['id']}\n"
                                      f"   Дата: {event['date_str']} ({weekday})\n"
                                      f"   Статус: {days_diff}{today_mark}\n"
                                      f"{'-' * 30}\n"
                                      )
        self.text_area.config(state=tk.NORMAL)
def main():
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()