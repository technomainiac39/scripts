import cursor as C
import pygame as py

#all the variables i use everywhere

current_scene = None
last_scene = None
next_scenes = None
window = None
running = False

sfx_volume = 1.0
bgm_volume = 1.0
current_music_name = ""

player_invincible = 1
player_reload = 1

def stop_current_music():
    py.mixer.music.stop()

def load_music(music_name, music_path):
    if music_name == "none" or music_path == "none":
        py.mixer.pause()

    elif current_music_name != music_name:
        py.mixer.music.stop()
        py.mixer.music.load(music_path)
        py.mixer.music.play(-1)


cursor = C.CustomCursor()