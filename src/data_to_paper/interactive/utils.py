import os
import subprocess
import sys


def open_file_on_os(file_path):
    """
    Open a file with the default application.
    """
    if sys.platform == 'win32':
        os.startfile(file_path)
    else:
        # For macOS and Linux, we use 'open' and 'xdg-open' respectively
        opener = 'open' if sys.platform == 'darwin' else 'xdg-open'
        try:
            subprocess.run([opener, file_path], check=False)
        except FileNotFoundError:
            pass
