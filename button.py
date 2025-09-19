import pygame as py
import globals as G



#the base class for all buttons 
#has a default method that is used when pressed that can be overwritten to provide customisation depending on the buttons given needs
# it uses the cursor to decide whether it has been pressed or not.

class Button(py.sprite.Sprite):
    

    def default_func():
        print("I have been pressed")


    def __init__(self, images, pos, *groups):
        super().__init__(groups)
        self.images = []
        for i in images:
             self.images.append(py.transform.scale(py.image.load(i),(320,480)))
        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.pos = py.Vector2(pos[0], pos[1])

        self.rect.topleft = pos
        self.mask = py.mask.from_surface(self.image)

        self.pressed = False
        self.function = self.default_func
    
    def draw(self, display):
        display.blit(self.image, self.pos)

    def update(self, cursor):
        self.pressed = False
        self.image = self.images[0]
        
        if py.sprite.collide_mask(self, cursor):

            self.image = self.images[1]
            #self.mask = py.mask.from_surface(self.image)

            if cursor.clicked:
                self.pressed = True
                print("pressed")
        
        if self.pressed:
            self.function()


# a child of the button class which is used to allow for the chaging of scenes (be that menus or scenes)
# takes a scene in the intit and then in the custom function to change the global current scene variable to the scene it wants to swap to.

class ChangeSceneButton(Button):
     
    def startgame(self):
         print(self.scene_to)
         #G.last_scene = G.current_scene
         G.current_scene = self.scene_to
         G.load_music(self.music_name, self.music_path)
    
    def __init__(self, images, pos, scene, scene_num,music_name, music_path,*groups):
          super().__init__(images, pos, groups)
          self.use_last = False
          self.scene_to = scene
          self.scene_num = scene_num
          
          self.music_name = music_name
          self.music_path = music_path

          if self.scene_to == None:
              self.use_last = True

          self.function = self.startgame

# a child of the button class that quits the game when pressed

class QuitButton(Button):

    def Quit(self):
        G.running = False

    def __init__(self, images, pos, *groups):
        super().__init__(images, pos, groups)
        self.function = self.Quit

#a child oif the button class that changes the volume of the game, it can either change the sfx volume or the bgm volume
# it can also be used to mute and unmute that given volume as well

class VolumeButton(Button):

    def change_volume(self):
        if self.volume_type == "sfx":
            if self.mute == 1:
                if self.mute_vol:
                    G.sfx_volume = 0
                    self.mute = 0
                else:
                    G.sfx_volume = G.sfx_volume + (0.1 * self.volume_change)
            else:
                if self.mute_vol:
                    G.sfx_volume = 1
                    self.mute = 1
                else:
                    G.sfx_volume = G.sfx_volume + (0.1 * self.volume_change)
            
            if G.sfx_volume > 1:
                G.sfx_volume = 1
            elif G.sfx_volume < 0:
                G.sfx_volume = 0

        elif self.volume_type == "bgm":
            if self.mute == 1:
                if self.mute_vol:
                    G.bgm_volume = 0
                    self.mute = 0
                else:
                    G.bgm_volume = G.bgm_volume + (0.1 * self.volume_change)
            else:
                if self.mute_vol:
                    G.bgm_volume = 1
                    self.mute = 1
                else:
                    G.bgm_volume = G.bgm_volume + (0.1 * self.volume_change)
            
            if G.bgm_volume > 1:
                G.bgm_volume = 1
            elif G.bgm_volume < 0:
                G.bgm_volume = 0
        
        print(str(G.sfx_volume), str(G.bgm_volume))


    def __init__(self, images, pos, UpOrDownOrMute,volume_type,*groups):
        super().__init__(images, pos, groups)
        self.volume_type = volume_type
        self.mute = 1
        self.mute_vol = False
        if UpOrDownOrMute == "Up":
            self.volume_change = 1
        elif UpOrDownOrMute == "Down":
            self.volume_change = -1
        else:
            self.volume_change = 0
            self.mute_vol = True
        self.function = self.change_volume

#a child the button class that is used to activate each of the cheats or all of them

class CheatButton(Button):
    
    def activate_cheats(self):
        if self.cheats_on == False:
            if self.cheat_type == "invincible":
                G.player_invincible = 0
            elif self.cheat_type == "no reload":
                G.player_reload = 1000
            elif self.cheat_type == "all":
                G.player_invincible = 0
                G.player_reload = 1000
            self.cheats_on = True
        
        elif self.cheats_on:
            if self.cheat_type == "invincible":
                G.player_invincible = 1
            elif self.cheat_type == "no reload":
                G.player_reload = 1
            elif self.cheat_type == "all":
                G.player_invincible = 1
                G.player_reload = 1
            self.cheats_on = False       
    
    def __init__(self, images, pos, cheat_type,*groups):
        super().__init__(images, pos, groups)
        self.cheat_type  = cheat_type
        self.cheats_on = False
        self.function = self.activate_cheats
        
        
# text which is similar to a bullet class that is used in the credits scene to make some scrolling credits

class Text(py.sprite.Sprite):

    raw_image = py.image.load("my sprites/player default.png")
    image = py.transform.scale(raw_image, (128,128))
    rect = image.get_rect()

    def __init__(self, start_pos,move_dir,image="my sprites/player default.png",*groups):
        super().__init__(groups)

        self.raw_image = py.image.load(image)
        self.image = py.transform.scale(self.raw_image,(512, 512))
        self.rect = self.image.get_rect()

        self.mask = py.mask.from_surface(self.image)

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.move_direction = py.Vector2(move_dir[0], move_dir[1])


    def move(self, seconds):
        self.pos += 0.5 * self.move_direction * seconds
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

    def draw(self, window):
        window.blit(self.image, self.pos)

    def update(self, seconds):
        self.move(seconds)

#text that changes its value depending on what varibalke its looking at
#this is a base class which is used to make changing text by overwriting its update method

class changingText(py.sprite.Sprite):
    raw_image = py.image.load("my sprites/player default.png")
    image = py.transform.scale(raw_image, (128,128))
    rect = image.get_rect()

    def __init__(self, start_pos ,images,*groups):
        super().__init__(groups)

        self.images = []
        for i in images:
             self.images.append(i)
        self.image = self.images[0]
        self.rect = self.image.get_rect()

        self.mask = py.mask.from_surface(self.image)

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

    def draw(self, window):
        window.blit(self.image, self.pos)
    
    def update(self, seconds):
        pass

# a child of the changing text class that checks what the given type of volume is at and the displays a percentage value of it

class VolumeText(changingText):

    def __init__(self, start_pos, images, volume_type,*groups):
        super().__init__(start_pos, images, groups)
        self.volume_type = volume_type

    def update(self, cursor):
        if self.volume_type == "sfx":
            if G.sfx_volume >0 and G.sfx_volume < 0.2:
                self.image = self.images[1]
                self.rect = self.image.get_rect()
        
            elif G.sfx_volume >=0.2 and G.sfx_volume < 0.3:
                self.image = self.images[2]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.3 and G.sfx_volume < 0.4:
                self.image = self.images[3]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.4 and G.sfx_volume < 0.5:
                self.image = self.images[4]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.5 and G.sfx_volume < 0.6:
                self.image = self.images[5]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.6 and G.sfx_volume < 0.7:
                self.image = self.images[6]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.7 and G.sfx_volume < 0.8:
                self.image = self.images[7]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.8 and G.sfx_volume < 0.9:
                self.image = self.images[8]
                self.rect = self.image.get_rect()

            elif G.sfx_volume >=0.9 and G.sfx_volume < 1:
                self.image = self.images[9]
                self.rect = self.image.get_rect()
            
            elif G.sfx_volume >= 1:
                self.image = self.images[10]
                self.rect = self.image.get_rect()
            
            else:
                self.image = self.images[0]
                self.rect = self.image.get_rect()

        elif self.volume_type == "bgm":
            if G.bgm_volume >0 and G.bgm_volume < 0.2:
                self.image = self.images[1]
                self.rect = self.image.get_rect()
        
            elif G.bgm_volume >=0.2 and G.bgm_volume < 0.3:
                self.image = self.images[2]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.3 and G.bgm_volume < 0.4:
                self.image = self.images[3]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.4 and G.bgm_volume < 0.5:
                self.image = self.images[4]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.5 and G.bgm_volume < 0.6:
                self.image = self.images[5]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.6 and G.bgm_volume < 0.7:
                self.image = self.images[6]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.7 and G.bgm_volume < 0.8:
                self.image = self.images[7]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.8 and G.bgm_volume < 0.9:
                self.image = self.images[8]
                self.rect = self.image.get_rect()

            elif G.bgm_volume >=0.9 and G.bgm_volume < 1:
                self.image = self.images[9]
                self.rect = self.image.get_rect()
            
            elif G.bgm_volume >= 1:
                self.image = self.images[10]
                self.rect = self.image.get_rect()
            
            else:
                self.image = self.images[0]
                self.rect = self.image.get_rect()

        self.image = py.transform.scale(self.image, (96,96))
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = self.pos.x, self.pos.y

#a child of the changing text class
#displays what cheats are currently active

class CheatText(changingText):
    
    def __init__(self, start_pos, images, *groups):
        super().__init__(start_pos, images, groups)
        
    def update(self, seconds):
        
        if G.player_invincible == 1 and G.player_reload == 1:
            self.image = self.images[0]
            self.rect = self.image.get_rect()
        
        elif G.player_invincible == 0 and G.player_reload > 1:
            self.image = self.images[1]
            self.rect = self.image.get_rect()
            
        elif G.player_invincible == 0 and G.player_reload == 1:
            self.image = self.images[2]
            self.rect = self.image.get_rect()
            
        elif G.player_reload > 1 and G.player_invincible == 1:
            self.image = self.images[3]
            self.rect = self.image.get_rect()
        
        self.image = py.transform.scale(self.image, (256,256))
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = self.pos.x, self.pos.y

#use for the wion screen
#changes scene when the enter key is pressed, not that youll ever see it tho :)

class InputKeyText(py.sprite.Sprite):
    
    def __init__(self, image, start_pos,scene, scene_num,*groups):
        super().__init__(groups)
        self.image = py.image.load(image)
        self.image = py.transform.scale(self.image, (208,20))
        self.rect = self.image.get_rect()
        self.pos = py.Vector2(start_pos[0], start_pos[1])
        
        self.rect.x, self.rect.y = self.pos.x, self.pos.y
        
        self.use_last = False
        self.scene_to = scene
        self.scene_num = scene_num
          
        if self.scene_to == None:
            self.use_last = True

    def draw(self, window):
        window.blit(self.image, self.pos)
        
    def update(self, seconds):
        keys = py.key.get_pressed()
        
        if keys[py.K_RETURN]:
            G.current_scene = self.scene_to