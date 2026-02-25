import subprocess

def open_app(app_name):
    try:
        subprocess.run(["open", "-a", app_name])
        return f"Opening {app_name}"
    except Exception as e:
        return f"Error opening {app_name}: {str(e)}"
    
def close_app(app_name):
    try:
        subprocess.run(["pkill", "-f", app_name])
        return f"Closing {app_name}"
    except Exception as e:
        return f"Error closing {app_name}: {str(e)}"