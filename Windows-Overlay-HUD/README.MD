\# Transparent Gaming Overlay HUD



A lightweight, borderless, and click-through Windows overlay built in Python using `tkinter`. It floats cleanly over your active games (like Roblox or Minecraft) to display essential live system hardware stats in a high-visibility yellow bubble font.



\## 🚀 Features



\* \*\*Styled UI:\*\* Large yellow bubble font designed to look great while playing in borderless fullscreen mode.

\* \*\*Live System Stats:\*\* Monitors CPU load, RAM utilization, and active NVIDIA RTX graphics card diagnostics (Load % and Temperature).

\* \*\*Smart Error 181 Protection:\*\* Automatically checks if the host system supports NVIDIA drivers. If it detects an AMD GPU or a missing environment, it switches to a clean error warning (`Error 181: Please contact owner`) instead of crashing.

\* \*\*Dual-Threaded Performance:\*\* Runs UI updates and heavy hardware scans on completely separate background timers to ensure zero game lag.



\---



\## 🛠️ Requirements



Make sure you have Python installed on your system along with the `psutil` library for tracking processor stats.



\### Installation



Open your Windows Command Prompt and run:

```cmd

pip install psutil

