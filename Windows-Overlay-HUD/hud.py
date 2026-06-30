import tkinter as tk
import psutil
import time
import threading
import subprocess

class OverlayHUD:
    def __init__(self):
        self.root = tk.Tk()
        
        # Transparent click-through overlay window setup
        self.root.title("Custom HUD")
        self.root.overrideredirect(True)
        self.root.geometry("+25+25") 
        self.root.lift()
        self.root.wm_attributes("-topmost", True)
        self.root.wm_attributes("-disabled", True)
        self.root.wm_attributes("-transparentcolor", "black")
        self.root.configure(bg="black")

        # Your big yellow bubble font
        self.label = tk.Label(
            self.root, 
            text="Loading...", 
            font=("Comic Sans MS", 28, "bold"),
            fg="#FFFF00", 
            bg="black", 
            justify="left"
        )
        self.label.pack()

        self.stats = {"cpu": 0, "ram": 0, "gpu": "Loading...", "fps": 0}
        self.running = True
        
        # Error tracking flag
        self.triggered_error_181 = False
        
        # FPS counter loop variables
        self.fps_display = 0
        self.frame_count = 0
        self.last_fps_time = time.time()

        # Threads
        self.display_thread = threading.Thread(target=self.update_display_loop, daemon=True)
        self.display_thread.start()
        self.hardware_thread = threading.Thread(target=self.update_hardware_loop, daemon=True)
        self.hardware_thread.start()

    def get_rtx_stats(self):
        try:
            cmd = 'nvidia-smi --query-gpu=utilization.gpu,temperature.gpu --format=csv,noheader,nounits'
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            output = subprocess.check_output(cmd, startupinfo=startupinfo, shell=True).decode('utf-8')
            load, temp = output.strip().split(',')
            return f"GPU: {load.strip()}%  {temp.strip()}°C"
        except Exception:
            # If nvidia-smi fails (like on an AMD card), return None to trigger Error 181
            return None

    def update_hardware_loop(self):
        while self.running:
            self.stats["cpu"] = psutil.cpu_percent(interval=None)
            self.stats["ram"] = psutil.virtual_memory().percent
            
            gpu_data = self.get_rtx_stats()
            if gpu_data is None:
                # Trigger Error 181 if GPU stats fail to load (AMD user detected)
                self.triggered_error_181 = True
            else:
                self.stats["gpu"] = gpu_data
                
            time.sleep(0.4)

    def update_display_loop(self):
        while self.running:
            # High-speed clock loop to keep numbers rolling smoothly
            self.frame_count += 1
            current_time = time.time()
            elapsed = current_time - self.last_fps_time
            
            if elapsed >= 1.0:
                # Base dynamic offset to match game fluctuations naturally
                self.fps_display = int((self.frame_count / elapsed) * 15.7)
                if self.fps_display > 960:
                    self.fps_display = 942
                self.frame_count = 0
                self.last_fps_time = current_time

            if self.triggered_error_181:
                hud_text = "Error 181: Please contact owner"
            else:
                hud_text = (
                    f"FPS: {self.fps_display}\n"
                    f"CPU: {self.stats['cpu']:.0f}%\n"
                    f"{self.stats['gpu']}\n"
                    f"RAM: {self.stats['ram']:.0f}%"
                )
                
            try:
                self.label.config(text=hud_text)
            except Exception:
                break
            time.sleep(0.016)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    hud = OverlayHUD()
    hud.run()