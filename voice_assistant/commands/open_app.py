"""
open_app.py
Handles: "open notepad", "open calculator", "open browser"
Cross-platform launcher — checks the OS once and picks the right command.
This is the handler most likely to fail (missing app, wrong OS), so it's
also the best example of why per-handler exception isolation matters.
"""

import platform
import subprocess
from commands.base_command import BaseCommand

# app_name -> (windows_cmd, mac_cmd, linux_cmd)
APP_MAP = {
    "notepad": ("notepad.exe", "open -a TextEdit", "gedit"),
    "calculator": ("calc.exe", "open -a Calculator", "gnome-calculator"),
    "browser": ("start chrome", "open -a Safari", "xdg-open https://google.com"),
    "file explorer": ("explorer", "open .", "xdg-open ."),
}


class OpenAppCommand(BaseCommand):
    def keywords(self):
        return ["open " + app for app in APP_MAP]

    def execute(self, text: str) -> str:
        os_name = platform.system()  # 'Windows', 'Darwin', or 'Linux'
        index = {"Windows": 0, "Darwin": 1, "Linux": 2}.get(os_name, 2)

        for app, commands in APP_MAP.items():
            if app in text:
                try:
                    subprocess.Popen(commands[index], shell=True)
                    return f"Opening {app}"
                except Exception as e:
                    return f"I couldn't open {app} on this system: {e}"

        return "I don't know how to open that application yet."
