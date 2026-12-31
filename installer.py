#installs all needed things and checks whether they exist

import sys
import subprocess
import src.handler as handler
import src.config as config
from pathlib import Path


def main():
    #installs the requirements
    config.install_requirements()


if __name__ == "__main__":
    main();
