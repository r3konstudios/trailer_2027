#handles installing all the dependencies needed 
#installs all the required dependencies for you 


# created a "config" file 
# i counldnt think of a proper name so i called it config . 
# its job is to install all the dependecies that the project needs before it runs the main driver first
# itll check if they exist , iif they do itll skip if not itll install them

import importlib.util
import src.handler as handler
import subprocess
import sys


def dependencies_exist():
    needed = ["moviepy", "manim", "PyInstaller"]
    for mod in needed:
        if importlib.util.find_spec(mod) is None:
            return False
    return True


def install_requirements():
    if dependencies_exist():
        print("[STATUS] Dependencies already exist, skipping install\n")
        return True

    # Check whether the path is valid
    if not handler.PATH_REQUIREMENTS.is_file():
        raise FileNotFoundError(f"[WARNING] Requirements file not found : {handler.PATH_REQUIREMENTS}\n")

    cmd = [sys.executable, "-m", "pip", "install", "-r", str(handler.PATH_REQUIREMENTS)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(
            f"Failed to install requirements (exit code {result.returncode}):\n"
            f"{result.stderr or result.stdout}"
        )
    else :
        print("[STATUS] Dependencies installed\n")
    return result