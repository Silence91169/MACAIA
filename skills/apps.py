"""macOS app-control tools that MACAIA's LLM router may call.

The app name comes from model output, so it is validated before it reaches
any system command, and it is always passed as an argument, never as shell or
AppleScript source text.
"""

import re
import subprocess

# Letters, digits, spaces and a few punctuation marks seen in real app names.
_APP_NAME = re.compile(r"^[A-Za-z0-9][\w .&'+-]{0,63}$")


def is_valid_app_name(app_name):
    return (
        isinstance(app_name, str)
        and bool(_APP_NAME.fullmatch(app_name))
        and app_name.strip() == app_name
    )


def open_app(app_name, run=subprocess.run):
    if not is_valid_app_name(app_name):
        return f"Refused: {app_name!r} is not a valid app name."
    result = run(["open", "-a", app_name], capture_output=True, text=True, timeout=15)
    if result.returncode != 0:
        return f"Could not open {app_name}."
    return f"Opening {app_name}"


def close_app(app_name, run=subprocess.run):
    """Ask the app to quit gracefully. Never pattern-kills processes."""
    if not is_valid_app_name(app_name):
        return f"Refused: {app_name!r} is not a valid app name."
    script = ["-e", "on run argv", "-e", "tell application (item 1 of argv) to quit", "-e", "end run"]
    result = run(["osascript", *script, app_name], capture_output=True, text=True, timeout=15)
    if result.returncode != 0:
        return f"Could not close {app_name}."
    return f"Closing {app_name}"
