import tkinter as tk
from tkinter import filedialog, messagebox
import os
from datetime import datetime
import webbrowser  
import urllib.parse 

# --- Проверка за Pillow ---
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

root = tk.Tk()
root.title("Мултимедиен редактор + Календар + Брояч")
root.geometry("1150x780")
root.configure(bg="#e0e0e0")

images_cache = []

# --- ФУНКЦИЯ ЗА ЦВЕТОВЕТЕ ---
def set_text_color(color):
    text_area.config(fg=color)

# --- ФУНКЦИЯ ЗА БРОЕНЕ НА ДУМИ И ЗНАЦИ ---
def update_status(event=None):
    # Вземаме целия текст
    content = text_area.get(1.0, tk.END).strip()
    # Броим думите
    words = len(content.split()) if content else 0
    # Броим знаците
    chars = len(content)
    # Обновяваме текста в статус бара
    status_bar.config(text=f"Думи: {words} | Знаци: {chars}")
    # Рестартираме флага за промяна
    text_area.edit_modified(False)

# --- ФУНКЦИЯ ЗА GOOGLE КАЛЕНДАР ---
def open_calendar_tool():
    cal_window = tk.Toplevel(root)
    cal_window.title("Добави в Google Calendar")
    cal_window.geometry("350x250")
    cal_window.configure(bg="#ecf0f1")

    tk.Label(cal_window, text="Заглавие на събитието:", bg="#ecf0f1").pack(pady=5)
    title_entry = tk.Entry(cal_window, width=30)
    title_entry.pack(pady=2)

    tk.Label(cal_window, text="Дата (ГГГГ-ММ-ДД):", bg="#ecf0f1").pack(pady=5)
    date_entry = tk.Entry(cal_window, width=30)
    date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    date_entry.pack(pady=2)

    def send_to_google():
        event_title = title_entry.get()
        event_date = date_entry.get().replace("-", "") 
        if event_title:
            base_url = "https://www.google.com/calendar/render?action=TEMPLATE"
            query = urllib.parse.urlencode({"text": event_title, "dates": f"{event_date}/{event_date}"})
            webbrowser.open(f"{base_url}&{query}")
            cal_window.destroy()
        else:
            messagebox.showwarning("Внимание", "Въведете заглавие!")

    tk.Button(cal_window, text="🚀 Отвори в Google Calendar", command=send_to_google, 
              bg="#4285F4", fg="white", font=("Arial", 10, "bold")).pack(pady=20)

# --- ОСНОВНИ ФУНКЦИИ ---
def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt")
    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text_area.get(1.0, tk.END))
        messagebox.showinfo("Успех", "Записано!")

def clear_text():
    if messagebox.askyesno("Потвърждение", "Изтриване на всичко?"):
        text_area.delete(1.0, tk.END)
        images_cache.clear()
        update_status() # Обновяваме брояча на 0

def insert_emoji():
    emoji_window = tk.Toplevel(root)
    emojis = ["😀", "😂", "😍", "😭", "🔥", "❤️", "👍", "😎", "🥰", "🎉"]
    for e in emojis:
        tk.Button(emoji_window, text=e, font=("Arial", 18), 
                  command=lambda em=e: [text_area.insert(tk.INSERT, em), update_status(), emoji_window.destroy()]).pack(side="left", padx=2)

def insert_symbol():
    symbols = ["★", "☆", "→", "✓", "✗", "∞", "☯", "♫", "⚡", "☀"]
    text_area.insert(tk.INSERT, " " + " ".join(symbols) + " ")
    update_status()

def insert_image():
    if not PIL_AVAILABLE: return
    file_path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.gif")])
    if file_path:
        img = Image.open(file_path)
        img.thumbnail((250, 250))
        photo = ImageTk.PhotoImage(img)
        images_cache.append(photo)
        text_area.image_create(tk.INSERT, image=photo)
        text_area.insert(tk.INSERT, "\n")
        update_status()

def open_media():
    file_path = filedialog.askopenfilename(filetypes=[("Media", "*.mp3 *.mp4 *.wav")])
    if file_path:
        os.startfile(file_path)

# --- ИНТЕРФЕЙС ---
toolbar = tk.Frame(root, bg="#2c3e50", pady=10)
toolbar.pack(side=tk.TOP, fill=tk.X)

# Бутони
tk.Button(toolbar, text="💾 Запази", command=save_file, bg="#2ecc71", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="🗑️ Изчисти", command=clear_text, bg="#e74c3c", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="🗓️ Календар", command=open_calendar_tool, bg="#34495e", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="😀 Емоджи", command=insert_emoji, bg="#f1c40f", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="★ Символи", command=insert_symbol, bg="#3498db", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="🖼️ Снимка", command=insert_image, bg="#9b59b6", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)
tk.Button(toolbar, text="🎵 Медия", command=open_media, bg="#e67e22", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=5)

# Палитра
tk.Label(toolbar, text="Цвят:", bg="#2c3e50", fg="white", font=("Arial", 9, "bold")).pack(side="left", padx=(15, 5))
text_palette = ["#c0392b", "#e67e22", "#f1c40f", "#27ae60", "#2980b9", "#8e44ad", "#2c3e50", "#7f8c8d", "#d35400", "#16a085"]
for col in text_palette:
    tk.Button(toolbar, bg=col, width=2, height=1, relief="flat", command=lambda c=col: set_text_color(c)).pack(side="left", padx=2)

# Поле за писане
text_area = tk.Text(root, font=("Calibri", 14), bg="#fffacd", fg="#2c3e50", undo=True, padx=10, pady=10)
text_area.pack(expand=True, fill='both')

# --- СТАТУС БАР (Броячът долу) ---
status_bar = tk.Label(root, text="Думи: 0 | Знаци: 0", anchor="e", bg="#e0e0e0", padx=10, font=("Arial", 10))
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# Свързваме писането с функцията за броене
text_area.bind('<<Modified>>', update_status)

root.mainloop()