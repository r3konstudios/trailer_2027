#this file is basically my version of an invetory handles things i dont want to keep typing
# im so nice - to myself LEZDUIT
# plan is to release this on new years 

from pathlib import Path
import sys
import subprocess

#project parent folder
PROJECT_PATH        = Path(__file__).resolve().parent;


#the path for requiremrnts
PATH_REQUIREMENTS   = PROJECT_PATH / "dependencies" / "requirements.txt"


#the path of my assets
PATH_ASSETS         = PROJECT_PATH / "assets"
PATH_TXT_ASSETS     = PATH_ASSETS  / "ascii_txt"
PATH_IMAGE_ASSETS   = PATH_ASSETS  / "images"
PATH_SOUND_EFFECTS  = PATH_ASSETS  / "soundeffects"  






