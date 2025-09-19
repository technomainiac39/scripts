import pygame as py     #imports all of the libraries
import sys              
import globals as G



py.init()                                                       #intitlises pygame and sets the display
G.window = py.display.set_mode((640,640))                       # the favonicon and caption and then sets running to true
py.display.set_caption("The edge of space")
py.display.set_icon(py.image.load("my sprites/favonicon.png"))
G.running = True
py.mouse.set_visible(False)     # sets nmouse to invisible


import SCENES as S              # imports scenes now that pygame is already initialised
#################################
test_clock = py.time.Clock()        # sets the clock which caps the fram rate to cooldown frames per second
elapsed = 0
cooldown = 100



G.current_scene = S.StartMenu   # sets the current scene to the start menu and the makes a list of scenes (no longer really needs to be called last scene but it is anyways)
G.last_scene = [S.StartMenu, S.Level1, S.LoseScene, S.CreditsScene, S.WinScene]
#G.next_scenes = [S.StartMenu]

while G.running:        # main game loop

    seconds = elapsed / 10      # calculates time passed since last run of loop
    
    for event in py.event.get():        # checks if the x button on the window has been pressed and quits
        if event.type == py.QUIT:
            G.running = False
        
    G.current_scene.update(seconds)     # updates the current scene

    G.window.fill((0,0,0))      # clears display and then draws current scene

    G.current_scene.draw()

    elapsed = test_clock.tick(cooldown)     # uses the clock to make game stuff happen
    py.display.update()                     # updates music volume and the display
    py.mixer.music.set_volume(G.bgm_volume)

py.quit()       # quits pygame and then closes program
sys.exit()
