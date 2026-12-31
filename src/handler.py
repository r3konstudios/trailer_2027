#this file is basically my version of an invetory handles things i dont want to keep typing
# im so nice - to myself LEZDUIT
# plan is to release this on new years 

from pathlib import Path
from manim import (
    BLACK,
    DOWN,
    FadeIn,
    FadeOut,
    ImageMobject,
    LEFT,
    Scene,
    Text,
    UP,
    VGroup,
    Write,
    config as manim_config,
)
from moviepy import (
    AudioFileClip,
    CompositeAudioClip,
    VideoFileClip,
    concatenate_audioclips,
)

#project parent folder
PROJECT_PATH        =Path(__file__).resolve().parent.parent


#the path for requiremrnts
PATH_REQUIREMENTS   = PROJECT_PATH / "dependencies" / "requirements.txt"


#the path of my assets
PATH_ASSETS         = PROJECT_PATH / "assets"
PATH_TXT_ASSETS     = PATH_ASSETS  / "ascii_txt"
PATH_IMAGE_ASSETS   = PATH_ASSETS  / "images"
PATH_SOUND_EFFECTS  = PATH_ASSETS  / "soundeffects"

#specific asset paths
PATH_CREDITS_TXT    = PATH_ASSETS / "credits.txt"
PATH_AVATAR_TXT     = PATH_TXT_ASSETS / "channelavatar.txt"
PATH_BANNER_TXT     = PATH_TXT_ASSETS / "channelbanner.txt"
PATH_AVATAR_IMG     = PATH_IMAGE_ASSETS / "ascii_avatar.png"
PATH_BANNER_IMG     = PATH_IMAGE_ASSETS / "ascii_banner.png"

PATH_MUSIC_SFX      = PATH_SOUND_EFFECTS / "driving-ambition.mp3"
PATH_SWEEP_SFX      = PATH_SOUND_EFFECTS / "fast-small-sweep-transition.wav"
PATH_SUSPENSE_SFX   = PATH_SOUND_EFFECTS / "game-show-suspense-waiting.wav"

PATH_MANIM_MEDIA    = PROJECT_PATH / "media"
PATH_OUTPUT_VIDEO   = PROJECT_PATH / "r3konstudios_credits_intro.mp4"

#video settings (5 minutes = 300 seconds)
VIDEO_WIDTH         = 1920
VIDEO_HEIGHT        = 1080
VIDEO_FPS           = 30
TARGET_DURATION     = 300.0


def load_credits_entries():
    entries = []
    if not PATH_CREDITS_TXT.is_file():
        return entries

    for raw_line in PATH_CREDITS_TXT.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("[PAUSE:") and line.endswith("]"):
            sec = line.removeprefix("[PAUSE:").removesuffix("]").strip()
            entries.append(("PAUSE", sec))
        elif line.startswith("[ACT]"):
            entries.append(("ACT", line.removeprefix("[ACT]").strip()))
        elif "::" in line:
            role, detail = [part.strip() for part in line.split("::", 1)]
            entries.append(("CREDIT", f"{role}  —  {detail}"))
        else:
            entries.append(("CREDIT", line))
    return entries


class R3konCreditsScene(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        entries = load_credits_entries()

        mobj_list = []
        for kind, content in entries:
            if kind == "PAUSE":
                continue
            if kind == "ACT":
                heading = Text(
                    content,
                    font="Monospace",
                    font_size=34,
                    color="#5ADCB4",
                    weight="BOLD",
                )
                mobj_list.append(heading)
            else:
                line = Text(
                    content,
                    font="Monospace",
                    font_size=22,
                    color="#EEF2F6",
                )
                mobj_list.append(line)

        credits_group = VGroup(*mobj_list).arrange(DOWN, buff=0.45, center=False)
        credits_group.move_to(DOWN * (self.camera.frame_height / 2 + credits_group.height / 2))

        overlays = []
        if PATH_BANNER_IMG.is_file():
            banner = ImageMobject(str(PATH_BANNER_IMG))
            banner.set_width(5.5)
            banner.to_edge(UP, buff=0.35)
            overlays.append(("banner", banner))

        if PATH_AVATAR_IMG.is_file():
            avatar = ImageMobject(str(PATH_AVATAR_IMG))
            avatar.set_width(2.2)
            avatar.to_corner(DOWN + LEFT, buff=0.35)
            overlays.append(("avatar", avatar))

        #cold open
        cold_open = Text(
            "R 3 K O N S T U D I O S  |  TWO FRIENDS • ROLL ONE",
            font="Monospace",
            font_size=28,
            color="#5ADCB4",
        )
        self.play(Write(cold_open, run_time=2.5))
        self.wait(1.5)
        self.play(FadeOut(cold_open, run_time=1.5))

        #5-minute scroll roll
        total_travel = self.camera.frame_height + credits_group.height + 2.0
        scroll_time = max(TARGET_DURATION - 10.0, 60.0)
        self.add(credits_group)

        banner_shown = False
        avatar_shown = False
        elapsed = 0.0
        step = 15.0

        while elapsed < scroll_time:
            dt = min(step, scroll_time - elapsed)
            fraction = dt / scroll_time
            anims = [credits_group.animate.shift(UP * (total_travel * fraction))]

            if elapsed >= 15.0 and not banner_shown:
                for name, mob in overlays:
                    if name == "banner":
                        anims.append(FadeIn(mob, run_time=1.2))
                banner_shown = True

            if elapsed >= 95.0 and banner_shown:
                for name, mob in overlays:
                    if name == "banner":
                        anims.append(FadeOut(mob, run_time=1.2))
                banner_shown = False

            if elapsed >= 145.0 and not avatar_shown:
                for name, mob in overlays:
                    if name == "avatar":
                        anims.append(FadeIn(mob, run_time=1.2))
                avatar_shown = True

            if elapsed >= 225.0 and avatar_shown:
                for name, mob in overlays:
                    if name == "avatar":
                        anims.append(FadeOut(mob, run_time=1.2))
                avatar_shown = False

            self.play(*anims, run_time=dt, rate_func=lambda t: t)
            elapsed += dt

        #closing beat
        finale = Text(
            "BE THE CHANGE  •  R3KONSTUDIOS",
            font="Monospace",
            font_size=30,
            color="#5ADCB4",
        )
        self.play(FadeIn(finale, run_time=1.5))
        self.wait(2.5)
        self.play(FadeOut(finale, run_time=1.0))


def render_credits_video():
    manim_config.media_dir = str(PATH_MANIM_MEDIA)
    manim_config.pixel_width = VIDEO_WIDTH
    manim_config.pixel_height = VIDEO_HEIGHT
    manim_config.frame_rate = VIDEO_FPS
    manim_config.verbosity = "WARNING"

    scene = R3konCreditsScene()
    scene.render()
    raw_video = Path(scene.renderer.file_writer.movie_file_path)

    video_clip = VideoFileClip(str(raw_video))
    duration = video_clip.duration
    audio_tracks = []

    if PATH_MUSIC_SFX.is_file():
        base_music = AudioFileClip(str(PATH_MUSIC_SFX))
        repeats = max(1, int(duration // max(base_music.duration, 0.1)) + 2)
        looped = concatenate_audioclips([AudioFileClip(str(PATH_MUSIC_SFX)) for _ in range(repeats)])
        audio_tracks.append(looped.subclipped(0, duration).with_volume_scaled(0.55))

    if PATH_SWEEP_SFX.is_file():
        for mark in [45.0, 115.0, 185.0, 250.0]:
            if mark < duration:
                sweep = AudioFileClip(str(PATH_SWEEP_SFX))
                clip_len = min(sweep.duration, duration - mark)
                audio_tracks.append(sweep.subclipped(0, clip_len).with_start(mark).with_volume_scaled(0.8))

    if PATH_SUSPENSE_SFX.is_file():
        start_t = 190.0
        if start_t < duration:
            suspense = AudioFileClip(str(PATH_SUSPENSE_SFX))
            clip_len = min(suspense.duration, duration - start_t)
            audio_tracks.append(suspense.subclipped(0, clip_len).with_start(start_t).with_volume_scaled(0.35))

    final_clip = video_clip.with_audio(CompositeAudioClip(audio_tracks)) if audio_tracks else video_clip
    final_clip.write_videofile(
        str(PATH_OUTPUT_VIDEO),
        fps=VIDEO_FPS,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
    )

    video_clip.close()
    final_clip.close()
    print(f"[STATUS] Exported credits video to {PATH_OUTPUT_VIDEO}\n")