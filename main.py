#main driver for R3konStudios end-credits video

import src.config as config
import src.handler as handler


def main():
    #check/install dependencies first
    config.install_requirements()

    #build the 5-minute credits video
    handler.render_credits_video()


if __name__ == "__main__":
    main()