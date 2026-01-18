import rumps
import time
import sys
import multiprocessing
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import subprocess

# --- TÊN FILE CẤU HÌNH ---
CONFIG_FILE = "settings.json"
PLIST_FILENAME = "com.phudigital.eyeguard.plist"
LAUNCH_AGENTS_DIR = os.path.expanduser("~/Library/LaunchAgents")

# --- CẤU HÌNH MẶC ĐỊNH ---
DEFAULT_CONFIG = {
    "work_minutes": 25,
    "short_break_minutes": 5,
    "long_break_minutes": 15,
    "long_break_interval": 4,
    "sound_enabled": True,
    "start_at_login": False
}

def load_config():
    """Đọc cấu hình từ file JSON"""
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'w') as f:
            json.dump(DEFAULT_CONFIG, f)
        return DEFAULT_CONFIG
    
    try:
        with open(CONFIG_FILE, 'r') as f:
            config = json.load(f)
            # Merge với default để tránh lỗi thiếu key khi update phiên bản mới
            for key, value in DEFAULT_CONFIG.items():
                if key not in config:
                    config[key] = value
            return config
    except:
        return DEFAULT_CONFIG

def save_config(config):
    """Lưu cấu hình vào file JSON"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f)

def update_startup_item(should_start, script_path):
    """Tạo hoặc xóa file plist để khởi động cùng macOS"""
    plist_path = os.path.join(LAUNCH_AGENTS_DIR, PLIST_FILENAME)
    
    if should_start:
        # Lấy đường dẫn tuyệt đối tới file command
        abs_script_path = os.path.abspath(script_path)
        
        plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.phudigital.eyeguard</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/bash</string>
        <string>{abs_script_path}</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>StandardErrorPath</key>
    <string>/tmp/com.phudigital.eyeguard.err</string>
    <key>StandardOutPath</key>
    <string>/tmp/com.phudigital.eyeguard.out</string>
</dict>
</plist>
"""
        try:
            if not os.path.exists(LAUNCH_AGENTS_DIR):
                os.makedirs(LAUNCH_AGENTS_DIR)
            with open(plist_path, 'w') as f:
                f.write(plist_content)
        except Exception as e:
            print(f"Lỗi tạo startup item: {e}")
    else:
        if os.path.exists(plist_path):
            try:
                os.remove(plist_path)
            except Exception as e:
                print(f"Lỗi xóa startup item: {e}")

# --- PROCESSS: MÀN HÌNH NGHỈ (OVERLAY) ---
def run_overlay_process(duration, message="Đến giờ nghỉ rồi!"):
    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.attributes('-topmost', True)
    root.configure(background='black')
    root.config(cursor="none")
    
    # Cho phép thoát khẩn cấp bằng ESC
    root.bind('<Escape>', lambda e: root.destroy())

    timer_var = tk.StringVar(value=str(duration))
    
    # Đồng hồ to
    label = tk.Label(
        root, 
        textvariable=timer_var, 
        font=("Helvetica", 150, "bold"), 
        fg="white", 
        bg="black"
    )
    label.place(relx=0.5, rely=0.5, anchor="center")
    
    # Lời nhắn
    msg_label = tk.Label(
        root,
        text=message,
        font=("Helvetica", 30),
        fg="#888888",
        bg="black"
    )
    msg_label.place(relx=0.5, rely=0.7, anchor="center")

    def update_overlay_timer():
        current = int(timer_var.get())
        if current > 0:
            timer_var.set(str(current - 1))
            root.after(1000, update_overlay_timer)
        else:
            root.destroy()

    root.after(1000, update_overlay_timer)
    root.mainloop()

# --- PROCESS: MÀN HÌNH CÀI ĐẶT ---
def run_settings_process():
    config = load_config()
    
    root = tk.Tk()
    root.title("Cài đặt EyeGuard")
    
    # Căn giữa màn hình
    window_width = 400
    window_height = 350
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    root.resizable(False, False)
    root.attributes('-topmost', True)

    # Style
    style = ttk.Style()
    style.configure('TLabel', font=('Helvetica', 12))
    style.configure('TButton', font=('Helvetica', 12))
    style.configure('TCheckbutton', font=('Helvetica', 12))

    # Variables
    work_var = tk.StringVar(value=str(config.get("work_minutes", 25)))
    short_break_var = tk.StringVar(value=str(config.get("short_break_minutes", 5)))
    long_break_var = tk.StringVar(value=str(config.get("long_break_minutes", 15)))
    interval_var = tk.StringVar(value=str(config.get("long_break_interval", 4)))
    sound_var = tk.BooleanVar(value=config.get("sound_enabled", True))
    startup_var = tk.BooleanVar(value=config.get("start_at_login", False))

    # Layout
    frame = ttk.Frame(root, padding="20")
    frame.pack(fill=tk.BOTH, expand=True)

    def create_row(label_text, var, row):
        ttk.Label(frame, text=label_text).grid(column=0, row=row, sticky=tk.W, pady=8)
        ttk.Entry(frame, textvariable=var, width=10).grid(column=1, row=row, sticky=tk.E, pady=8)

    # Time Settings
    ttk.Label(frame, text="⏱ THỜI GIAN", font=("Helvetica", 10, "bold")).grid(column=0, row=0, sticky=tk.W, pady=(0, 10))
    create_row("Làm việc (phút):", work_var, 1)
    create_row("Nghỉ ngắn (phút):", short_break_var, 2)
    create_row("Nghỉ dài (phút):", long_break_var, 3)
    create_row("Số phiên làm trước khi nghỉ dài:", interval_var, 4)

    # Feature Settings
    ttk.Label(frame, text="⚙️ TÙY CHỌN", font=("Helvetica", 10, "bold")).grid(column=0, row=5, sticky=tk.W, pady=(15, 10))
    
    ttk.Checkbutton(frame, text="Phát âm thanh khi hết giờ", variable=sound_var).grid(column=0, row=6, columnspan=2, sticky=tk.W, pady=5)
    ttk.Checkbutton(frame, text="Khởi động cùng máy tính", variable=startup_var).grid(column=0, row=7, columnspan=2, sticky=tk.W, pady=5)

    def save_and_close():
        try:
            new_config = {
                "work_minutes": int(work_var.get()),
                "short_break_minutes": int(short_break_var.get()),
                "long_break_minutes": int(long_break_var.get()),
                "long_break_interval": int(interval_var.get()),
                "sound_enabled": sound_var.get(),
                "start_at_login": startup_var.get()
            }
            
            # Cập nhật file plist khởi động
            update_startup_item(new_config["start_at_login"], "start_eye_guard.command")
            
            save_config(new_config)
            messagebox.showinfo("Thành công", "Đã lưu cài đặt!\nThay đổi sẽ áp dụng từ chu kỳ tiếp theo.")
            root.destroy()
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng chỉ nhập số nguyên cho các trường thời gian.")

    save_btn = ttk.Button(frame, text="Lưu & Đóng", command=save_and_close)
    save_btn.grid(column=0, row=8, columnspan=2, pady=20)

    root.mainloop()


# --- APP CHÍNH ---
class EyeGuardApp(rumps.App):
    def __init__(self):
        super(EyeGuardApp, self).__init__("EyeGuard")
        
        # Load Config
        self.config = load_config()
        self.pomodoro_count = 0
        
        # Initial State
        self.state = "WORK" # WORK, SHORT_BREAK, LONG_BREAK
        self.current_time_seconds = self.config["work_minutes"] * 60
        
        # Timer
        self.timer = rumps.Timer(self.tick, 1)
        self.timer.start()

    def reload_config_safe(self):
        """Tải lại config để cập nhật thay đổi mới nhất"""
        self.config = load_config()

    def play_sound(self):
        if self.config.get("sound_enabled", True):
            # Dùng âm thanh hệ thống macOS
            subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"])

    @rumps.clicked("Nghỉ ngơi ngay (Ngắn)")
    def force_short_break(self, _):
        self.start_break(type="short")

    @rumps.clicked("Nghỉ ngơi ngay (Dài)")
    def force_long_break(self, _):
        self.start_break(type="long")

    @rumps.clicked("Cài đặt")
    def open_settings(self, _):
        p = multiprocessing.Process(target=run_settings_process)
        p.start()

    def tick(self, _):
        # Update title based on state
        interval = self.config.get("long_break_interval", 4)
        status_text = f"Chu kỳ: {self.pomodoro_count}/{interval}"
        
        # Re-build menu dynamic items (để update text Chu kỳ nếu setting thay đổi)
        # Rumps không hỗ trợ dynamic menu dễ dàng, ta chỉ update title
        # Nhưng để đơn giản, ta chỉ hiển thị thời gian ở title bar
        
        if self.current_time_seconds > 0:
            mins, secs = divmod(self.current_time_seconds, 60)
            
            # Icon trạng thái
            if self.state == "WORK":
                prefix = "🍅" 
            elif self.state == "SHORT_BREAK":
                prefix = "☕"
            else:
                prefix = "🌴"
                
            self.title = f"{prefix} {mins:02d}:{secs:02d}"
            self.current_time_seconds -= 1
        else:
            # Hết giờ đếm ngược
            self.play_sound()
            self.on_timer_finish()

    def on_timer_finish(self):
        if self.state == "WORK":
            # Kết thúc phiên làm việc
            self.pomodoro_count += 1
            interval = self.config.get("long_break_interval", 4)
            
            if self.pomodoro_count >= interval:
                self.start_break(type="long")
            else:
                self.start_break(type="short")
        else:
            # Kết thúc giờ nghỉ -> Quay lại làm việc
            self.start_work()

    def start_break(self, type="short"):
        self.reload_config_safe()
        
        if type == "short":
            self.state = "SHORT_BREAK"
            duration = self.config["short_break_minutes"] * 60
            msg = "Nghỉ ngắn chút nào..."
        else:
            self.state = "LONG_BREAK"
            duration = self.config["long_break_minutes"] * 60
            msg = "Bạn đã làm rất tốt! Nghỉ dài nhé."
            self.pomodoro_count = 0 # Reset chu kỳ sau khi nghỉ dài

        self.current_time_seconds = duration
        
        # Gọi Overlay
        p = multiprocessing.Process(target=run_overlay_process, args=(duration, msg))
        p.start()
        p.join() # Chờ nghỉ xong
        
        # Sau khi nghỉ xong -> Tự động chuyển sang làm việc
        self.start_work()

    def start_work(self):
        self.reload_config_safe()
        self.state = "WORK"
        self.current_time_seconds = self.config["work_minutes"] * 60
        
        # Thông báo hệ thống
        rumps.notification("EyeGuard", "Hết giờ nghỉ", "Bắt đầu phiên làm việc mới!")

if __name__ == "__main__":
    multiprocessing.set_start_method("spawn")
    EyeGuardApp().run()
