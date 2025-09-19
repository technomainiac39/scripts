import pygame as py         #imports all libraries
import math
import random as rd
import os

import player as P
import enemy as E
import bullets as B
import bad_boy as Bss
import button as Bt
import hpBar as H
import cursor as C
import globals as G

# The scene class is basically a class for the levels of the game
# it handles draw and updating its player and enemies
# it also handles the spawing of waves which it does in parts to keep the waves varyed and to keep the player from being completley overwhelmed
# its update and draw methods have to be called in the main game loop when it is the current scene for it to be run





class Scene():      # the scene class is like the container for every level

    def __init__(self, display):    # called when creating a new scene

        self.type = type                            #sets all variables to default values
        self.entities = py.sprite.Group()
        self.enemy_bullets = py.sprite.Group()
        self.player_bullets = py.sprite.Group()
        self.display = display
        self.hpBar = None
        self.boss = None
        self.wave_cd = 500
        self.wave_count = 0
        self.wave_pt_cd = 0
        self.wave_type = 0
        self.wave_pt_count = 0
        self.wave_spawned = True
        self.wave_complete = True
        self.boss_defeated = False

        
        self.player = P.Player((250,500), self.player_bullets ,self.enemy_bullets)      #sets player
        self.hpBar = H.HpBar((0,-45), self.player.hp)

        self.scene_to = []   


    

    def spawn_wave(self):                   #spawns all the enemies
        if self.wave_type == 1:             #checks wave type and if the cooldown for each aprt of the wave to spawn is zero it spawns that part of the wave then it increases count sets the cooldown again and repeats
            self.wave_pt_count += 1         # if all wave parts have been spawned it sets wave spawned to true and doesnt spaw anything else until the next wave
            if self.wave_pt_count == 1:
                self.wave_cd = 780
                E.Enemy1((0,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((100,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((200,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((300,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((400,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((500,0), self.player_bullets, self.enemy_bullets, self.entities)
                self.wave_pt_cd = 180
            elif self.wave_pt_count == 2:
                E.Enemy2((0,300), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((500,300), self.player_bullets, self.enemy_bullets, -1,self.entities)
                self.wave_pt_cd = 240
            elif self.wave_pt_count == 3:
                E.Enemy1((100,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((200,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((300,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((400,0), self.player_bullets, self.enemy_bullets, self.entities)
                self.wave_pt_cd = 180
            else:
                self.wave_spawned = True
                
        
        elif self.wave_type == 2:
            self.wave_pt_cd = 180
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                self.wave_cd = 720
                E.Enemy1((100,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((200,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((300,0), self.player_bullets, self.enemy_bullets, self.entities)
                E.Enemy1((400,0), self.player_bullets, self.enemy_bullets, self.entities)
            elif self.wave_pt_count == 2:
                E.Enemy2((0,200), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((500,200), self.player_bullets, self.enemy_bullets, -1,self.entities)
                E.Enemy2((0,400), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((500,400), self.player_bullets, self.enemy_bullets, -1,self.entities)
            elif self.wave_pt_count == 3:
                E.Enemy3((100,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy3((500,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
            else:
                self.wave_spawned = True
        
        elif self.wave_type == 3:
            self.wave_pt_cd = 120
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                self.boss = Bss.Boss((250,0) ,self.player,self.player_bullets, self.enemy_bullets)
                print(self.boss)
            else:
                self.wave_spawned = True
        
        elif self.wave_type == 4:
            self.wave_pt_cd = 120
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                self.wave_cd -=720
                E.Enemy3((100,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy3((300,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy3((500,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
            elif self.wave_pt_count == 2:
                E.Enemy3((300,100), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((0,200), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((500,200), self.player_bullets, self.enemy_bullets, -1,self.entities)
                E.Enemy2((0,400), self.player_bullets, self.enemy_bullets, 1,self.entities)
                E.Enemy2((500,400), self.player_bullets, self.enemy_bullets, -1,self.entities)
            else:
                self.wave_spawned = True

    def make_wave(self):                #decides what type of wave to spawn using the randint method
        choice = rd.randint(1, 3)
        if choice == 1:
            self.wave_type = 1
        elif choice == 2:
            self.wave_type = 2
        elif choice  == 3:
            self.wave_type = 4
        
        self.wave_pt_cd = 0
        self.wave_pt_count = 0



    def draw(self):                             #called in the main game loop and is what draws every entity to the screen
        self.entities.draw(self.display)
        if self.boss:                              # checks if a boss have been spawed and if it has draws that to screen
            self.boss.draw(self.display)               # each draw method takes a display which is what it will blit itself to
        self.player.bullets.draw(self.display)
        self.player.draw(self.display)
        self.enemy_bullets.draw(self.display)

        if self.hpBar:                              #cehcks for hp var and then draws to screen
            self.hpBar.draw(self.display)

        G.cursor.draw(self.display)                 #draws the global cursor to the screen

    def update(self, delta):                        #called every frame to run entity logic

        G.cursor.update()

        #print(str(self.wave_complete))
        self.wave_cd -= 1 * delta
        self.wave_pt_cd -= 1 * delta
        self.player.update(delta)
        if self.boss:                                                       #if boss is spawned updates it
            boss_dead = self.boss.update(delta, self.player)
            if boss_dead == True:
                self.wave_complete = True           #cehcks if boss is dead
                self.boss_defeated = True
                self.boss = None
                print("defeated")
                print(self.wave_count)
                print(self.entities)
                
        self.entities.update(delta)                 #updates all sprites inthe entity sprite group
        self.enemy_bullets.update(delta)            #updates all enemy bullets

        self.player.bullets.update(delta)           #updates all player bullets

        if self.hpBar:
            self.hpBar.update(self.player.hp)   

        if self.player.hp == 0:
            self.player.hp = 5
            self.boss = None
            self.wave_count = 0
            self.wave_pt_count = 0
            self.entities.empty()
            self.player_bullets.empty()
            self.enemy_bullets.empty()
            self.player.pos = py.Vector2(250,500)
            G.current_scene = G.last_scene[2]

        for sprite in self.entities:
            if sprite.states["dead"] == True and sprite.death_timer <= 0:
                self.entities.remove(sprite)

            elif sprite.pos.y > py.display.get_window_size()[1] or sprite.pos.x > py.display.get_window_size()[0] or sprite.pos.x < -64:
                self.entities.remove(sprite)
        
        if self.wave_spawned and self.wave_cd <= 0 and len(self.entities) == 0 and self.wave_count <= 10:
            self.wave_complete = True

        if self.wave_complete:
            print("complete wave")
            print(self.entities)
            if self.wave_count < 10:
                self.make_wave()
                self.wave_cd = 400
                self.wave_count += 1
                self.wave_spawned = False
                self.wave_complete = False
            
            elif self.wave_cd <= 0 and self.boss_defeated == False and self.wave_count == 10 and self.wave_complete == True:
                self.wave_type = 3
                self.entities.empty()
                self.wave_cd == 500
                self.wave_pt_cd = 0
                self.wave_pt_count = 0
                self.wave_count += 1
                self.wave_complete = False
                self.wave_spawned = False

            elif self.wave_count > 10 and self.boss_defeated and len(self.entities) == 0:
                self.player.hp = 5
                self.wave_count = 0
                self.wave_pt_count = 0
                self.entities.empty()
                self.player_bullets.empty()
                self.enemy_bullets.empty()
                self.player.pos = py.Vector2(100,300)
                G.current_scene = G.last_scene[4]
            
        else:
            if self.wave_pt_cd <= 0:
                self.spawn_wave()


# the menu class is the equivilent of the scene class except for all menus in the game
# instead of drawing the player and enemies it mainly handles the drawing of buttons these various buttons are used 
#to create the ui of each menu
# it works the same as the scene class by asighning it to the current scene and running its draw and update methods in the main game loop


class Menu():

    def __init__(self, display, types, scenes=[]):
        self.display = display
        self.Buttons = py.sprite.Group()
        self.Entities = py.sprite.Group()
        self.Scene = scenes
        self.type = types 
        #self.use_last = False
        self.background = None

        
        if self.type == "main menu":
            self.background = py.transform.scale(py.image.load("my sprites/backgrounds/main menu background.png"),(640,640))
            Bt.ChangeSceneButton(["my sprites/buttons/button0.png", "my sprites/buttons/button2.png"], (-67, 25), self.Scene[0] , 0,"none", "none",self.Buttons)
            Bt.ChangeSceneButton(["my sprites/buttons/button1.png", "my sprites/buttons/button3.png"], (-75, 100), self.Scene[1], 1,"main menu", "my sounds/bgm/test wav.wav",self.Buttons)
            Bt.QuitButton(["my sprites/buttons/button4.png", "my sprites/buttons/button5.png"], (-75, 150), self.Buttons)

            G.load_music("main menu", "my sounds/bgm/test wav.wav")
        
        elif self.type == "options":
            #self.use_last = True
            Bt.ChangeSceneButton(["my sprites/buttons/button10.png", "my sprites/buttons/button11.png"], (-50, 300),  None, 0 ,"main menu", "my sounds/bgm/test wav.wav",self.Buttons)
            Bt.ChangeSceneButton(["my sprites/buttons/button6.png", "my sprites/buttons/button7.png"], (-75, 350),  None, 3 ,"none","none",self.Buttons)
            self.background = py.transform.scale(py.image.load("my sprites/backgrounds/main menu background.png"),(640,640))
            Bt.VolumeButton(["my sprites/buttons/button12.png", "my sprites/buttons/button13.png"], (-50, 50), "Mute", "sfx", self.Buttons)
            Bt.VolumeButton(["my sprites/buttons/volume0.png", "my sprites/buttons/volume1.png"], (150, 50), "Up", "sfx", self.Buttons)
            Bt.VolumeButton(["my sprites/buttons/volume2.png", "my sprites/buttons/volume3.png"], (210, 50), "Down", "sfx", self.Buttons)
            Bt.VolumeText((430, 275), [py.image.load("my sprites/text/percents/pixil-frame-10.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-9.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-8.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-7.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-6.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-5.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-4.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-3.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-2.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-1.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-0.png"),], "sfx", self.Buttons)

            Bt.VolumeButton(["my sprites/buttons/button14.png", "my sprites/buttons/button15.png"], (-50, 100), "Mute", "bgm", self.Buttons)
            Bt.VolumeButton(["my sprites/buttons/volume0.png", "my sprites/buttons/volume1.png"], (150, 100), "Up", "bgm", self.Buttons)
            Bt.VolumeButton(["my sprites/buttons/volume2.png", "my sprites/buttons/volume3.png"], (210, 100), "Down", "bgm", self.Buttons)
            Bt.VolumeText((430, 325), [py.image.load("my sprites/text/percents/pixil-frame-10.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-9.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-8.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-7.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-6.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-5.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-4.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-3.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-2.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-1.png"),
                                        py.image.load("my sprites/text/percents/pixil-frame-0.png"),], "bgm", self.Buttons)

            Bt.CheatButton(["my sprites/buttons/cheat0.png", "my sprites/buttons/cheat1.png"], (-75, 150), "all", self.Buttons )
            Bt.CheatButton(["my sprites/buttons/cheat2.png", "my sprites/buttons/cheat3.png"], (-25, 200), "invincible", self.Buttons )
            Bt.CheatButton(["my sprites/buttons/cheat4.png", "my sprites/buttons/cheat5.png"], (250, 200), "no reload", self.Buttons )
            Bt.CheatText((200, 375), [py.image.load("my sprites/text/cheats/pixil-frame-3.png"),
                                        py.image.load("my sprites/text/cheats/pixil-frame-2.png"),
                                        py.image.load("my sprites/text/cheats/pixil-frame-0.png"),
                                        py.image.load("my sprites/text/cheats/pixil-frame-1.png")], self.Buttons)
            
            G.load_music("main menu", "my sounds/bgm/test wav.wav")

        elif self.type == "lose":
            #self.use_last = True
             Bt.ChangeSceneButton(["my sprites/buttons/button8.png", "my sprites/buttons/button9.png"], (-67, 25),  None, 1 ,"none", "none",self.Buttons)
             Bt.ChangeSceneButton(["my sprites/buttons/button10.png", "my sprites/buttons/button11.png"], (-50, 100),  None, 0 ,"main menu", "my sounds/bgm/test wav.wav",self.Buttons)
             Bt.QuitButton(["my sprites/buttons/button4.png", "my sprites/buttons/button5.png"], (-75, 150), self.Buttons)
             self.background = py.transform.scale(py.image.load("my sprites/backgrounds/game over background.png"),(640,640))


        elif self.type == "win":
            self.background = py.transform.scale(py.image.load("my sprites/backgrounds/game won background.png"),(640,640))
            Bt.InputKeyText("my sprites/text/input text/pixil-frame-0.png", (25,350), self.Scene[0], 2,self.Buttons)


    def draw(self):
        self.display.blit(self.background, (0,0))
        self.Entities.draw(self.display)
        self.Buttons.draw(self.display)
        G.cursor.draw(self.display)
 
    def update(self, delta):
        G.cursor.update()

        for Button in self.Buttons:
            if isinstance(Button, Bt.ChangeSceneButton):
                if Button.use_last:
                    Button.scene_to = G.last_scene[Button.scene_num]

        self.Buttons.update(G.cursor)
        self.Entities.draw(delta)

class Credits():

    def __init__(self, display):
        self.display = display
        self.entities = py.sprite.Group()

        self.wave_complete = True
        self.wave_count = 0
        self.wave_cd = 0
        self.wave_pt_count = 0
        self.wave_pt_cd = 0
        #Bt.Text((100,0), (0, 1), "my sprites/text/pixil-frame-0.png", self.entities)

    def make_wave(self):
        self.wave_count += 1
        self.wave_pt_cd = 0
        self.wave_pt_count = 0

    def spawn_wave(self):
        self.wave_pt_cd = 60
        if self.wave_count == 1:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-1.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            elif self.wave_pt_count == 3:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-2.png", self.entities)
            elif self.wave_pt_count == 4:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 5:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 6:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            else:
                self.wave_complete = True
        
        elif self.wave_count == 2:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-3.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            elif self.wave_pt_count == 3:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-4.png", self.entities)
            elif self.wave_pt_count == 4:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 5:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 6:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            else:
                self.wave_complete = True
        
        elif self.wave_count == 3:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-5.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            elif self.wave_pt_count == 3:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-6.png", self.entities)
            elif self.wave_pt_count == 4:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 5:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 6:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            else:
                self.wave_complete = True
        
        elif self.wave_count == 4:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-8.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            elif self.wave_pt_count == 3:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-9.png", self.entities)
            elif self.wave_pt_count == 4:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 5:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
            elif self.wave_pt_count == 6:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            else:
                self.wave_complete = True
            
        elif self.wave_count == 5:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-7.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 200

            else:
                self.wave_complete = True
        
        elif self.wave_count == 6:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-10.png", self.entities)
                
            elif self.wave_pt_count == 2:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-0.png", self.entities)
                self.wave_pt_cd = 500

            else:
                self.wave_complete = True
                
        elif self.wave_count == 7:
            self.wave_pt_count += 1
            if self.wave_pt_count == 1:
                Bt.Text((100,700), (0, -1), "my sprites/text/pixil-frame-11.png", self.entities)
                self.wave_pt_cd = 1750

            else:
                self.wave_complete = True

        elif self.wave_count == 8:
            self.wave_count = 0
            self.entities.empty()
            self.wave_part_cd = 0
            self.wave_cd = 0
            self.wave_complete = True
            G.current_scene = G.last_scene[0]



    def draw(self):
        self.entities.draw(self.display)
        G.cursor.draw(self.display)

    def update(self, delta):
        self.wave_cd -= 1 * delta
        self.wave_pt_cd -= 1 * delta
        G.cursor.update()
        self.entities.update(delta)

        for sprite in self.entities:
            if sprite.pos.y < -200 or sprite.pos.x > py.display.get_window_size()[0]:
                self.entities.remove(sprite)

        if self.wave_complete:
            if self.wave_cd <= 0:
                self.make_wave()
                self.wave_cd = 150
                self.wave_complete = False
    
        else:
            if self.wave_pt_cd <= 0:
                self.spawn_wave()
