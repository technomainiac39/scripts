import pygame as py
import math
import random
import os

import bullets as B
import globals as G

#enemy 1 is the most simple enemy, moves down and shoots down

class Enemy1(py.sprite.Sprite):

    def __init__(self, start_pos, player_bullets,bulletGroup,*groups):
        super().__init__(*groups)

        self.images_idle = [py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle0.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle1.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle2.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle3.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle4.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle5.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle6.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy1/idle7.png"),(128, 128)), False, True),]

        self.images_death = [py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion0.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion1.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion2.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion3.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion4.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion5.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion6.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion7.png"),(128, 128)), False, True),  
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion8.png"),(128, 128)), False, True),]



        self.image = self.images_idle[0]

        self.rect = self.image.get_rect()
        self.direction = 1

        self.hp = 1
        self.invinc_cd = 0
        self.death_timer = 135

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.player_bullets = player_bullets
        self.bullets = bulletGroup
        self.cooldown = 0
        self.animation_cooldown = 0


        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.past_states = {"moving" : True, "shooting": False, "dead" : False}
        self.frame = 0

        self.shoot_sfx = py.mixer.Sound("my sounds/sound effects/bullet shot 3.wav")
        self.explosion_sfx = py.mixer.Sound("my sounds/sound effects/explosion 1.wav")

    def draw(self, display):
        display.blit(self.image, self.pos)


    def state_machine(self, hit, seconds):

        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.cooldown -= 1 * seconds
        self.animation_cooldown -= 1 * seconds
        self.invinc_cd -= 1 * seconds
        shoot_today = 1
        self.shoot_sfx.set_volume(G.sfx_volume * 0.8)

        if hit == True and self.invinc_cd <= 0:
            self.invinc_cd = 20
            self.hp -= 1

        if self.hp <= 0:
            if self.past_states["dead"] == False:
                self.frame = 0
                self.direction = 0
                self.explosion_sfx.set_volume(G.sfx_volume)
                self.explosion_sfx.play()
            self.states["dead"] = True
            self.death_timer -= 1

            if self.animation_cooldown <= 0:
                self.animation_cooldown = 15
                if self.frame > len(self.images_death) - 1:
                    self.frame = 0

                self.image = self.images_death[self.frame]
                self.frame += 1
            
            self.past_states = self.states
            return
        
        if self.cooldown <= 0:
            shoot_today = random.randint(1, 5)

        if shoot_today == 5:
            B.Bullet((self.pos.x, self.pos.y + 64), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
            self.shoot_sfx.play()
            self.cooldown = 120

        ######################

        if self.animation_cooldown <= 0:
            self.animation_cooldown = 20

            if self.frame > len(self.images_idle) - 1:
                self.frame = 0

            self.image = self.images_idle[self.frame]
            self.frame += 1
        
        self.past_states = self.states

    def collision_test(self):
        hit = None
        hurt = False
        for sprite in self.player_bullets:
            hit = py.sprite.collide_mask(self, sprite)
            if hit:
                hurt = True
                self.player_bullets.remove(sprite)
                del sprite
                break
        
        return hurt


    def move(self):
        if self.states["moving"]:
            self.pos.y += 1 * self.direction
            self.rect.y = self.pos.y
        
        hit = self.collision_test()
        return hit

    def update(self, seconds):
        hit = self.move()
        self.state_machine(hit, seconds)

        for sprite in self.bullets:
            if sprite.live <= 0:   
                self.bullets.remove(sprite)
                del sprite

            elif sprite.pos.y > py.display.get_window_size()[1] or sprite.pos.x > py.display.get_window_size()[0]:
                self.bullets.remove(sprite)
                del sprite


#########################################################################

#enemy 2 moves sidways and shoots down, a little more beefy than enemy1

class Enemy2(py.sprite.Sprite):

    def __init__(self, start_pos, player_bullets,bulletGroup,direction,*groups):
        super().__init__(*groups)

        self.images_idle = [py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle00.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle01.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle02.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle03.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle04.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle05.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle06.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle07.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle08.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/enemy2/idle09.png"),(128, 128)), False, True),]

        self.images_death = [py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion0.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion1.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion2.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion3.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion4.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion5.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion6.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion7.png"),(128, 128)), False, True),  
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion8.png"),(128, 128)), False, True),]



        self.image = self.images_idle[0]

        self.rect = self.image.get_rect()
        self.hp = 5
        self.invinc_cd = 0
        self.death_timer = 135

        self.direction = direction
        if direction == 1:
            self.rotate = 90
        elif direction == -1:
            self.rotate = 270
        else:
            self.rotate = 0

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.player_bullets = player_bullets
        self.bullets = bulletGroup
        self.cooldown = 0
        self.animation_cooldown = 0


        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.past_states = {"moving" : True, "shooting": False, "dead" : False}
        self.frame = 0

        self.shoot_sfx = py.mixer.Sound("my sounds/sound effects/bullet shot 4.wav")
        self.explosion_sfx = py.mixer.Sound("my sounds/sound effects/explosion 2.wav")

    def draw(self, display):
        display.blit(self.image, self.pos)


    def state_machine(self, hit, seconds):

        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.cooldown -= 1 * seconds
        self.animation_cooldown -= 1 * seconds
        self.invinc_cd -= 1 * seconds
        shoot_today = 1
        self.shoot_sfx.set_volume(G.sfx_volume  * 0.8)

        if hit == True and self.invinc_cd <= 0:
            self.invinc_cd = 20
            self.hp -= 1
        
        if self.hp <= 0:
            if self.past_states["dead"] == False:
                self.frame = 0
                self.direction = 0
                self.explosion_sfx.set_volume(G.sfx_volume)
                self.explosion_sfx.play()
            self.states["dead"] = True
            self.death_timer -= 1

            if self.animation_cooldown <= 0:
                self.animation_cooldown = 15
                if self.frame > len(self.images_death) - 1:
                    self.frame = 0

                self.image = self.images_death[self.frame]
                self.frame += 1
            
            self.past_states = self.states
            return
        
        if self.cooldown <= 0:
            shoot_today = random.randint(1, 5)

        if shoot_today == 5:
            self.shoot_sfx.play()
            B.Bullet((self.pos.x, self.pos.y + 64), (0,1), "my sprites/bullets/bullet2.png",self.bullets)
            self.cooldown = 120

        ######################

        if self.animation_cooldown <= 0:
            self.animation_cooldown = 20

            if self.frame > len(self.images_idle) - 1:
                self.frame = 0
            
            self.image = py.transform.rotate(self.images_idle[self.frame], self.rotate)
            self.frame += 1
        
        self.past_states = self.states

    def collision_test(self):
        hit = None
        hurt = False
        for sprite in self.player_bullets:
            hit = py.sprite.collide_mask(self, sprite)
            if hit:
                hurt = True
                self.player_bullets.remove(sprite)
                del sprite
                break
        
        return hurt


    def move(self):
        if self.states["moving"]:
            self.pos.x += 1 * self.direction
            self.rect.x = self.pos.x
        
        hit = self.collision_test()
        return hit

    def update(self, seconds):
        hit = self.move()
        self.state_machine(hit, seconds)

        for sprite in self.bullets:
            if sprite.live <= 0:   
                self.bullets.remove(sprite)
                del sprite

            elif sprite.pos.y > py.display.get_window_size()[1] or sprite.pos.x > py.display.get_window_size()[0]:
                self.bullets.remove(sprite)
                del sprite
            

#####################################

#enemy 3 moves left and right or just stays still, shoots down again, still more beefy than enemy1

class Enemy3(py.sprite.Sprite):

    def __init__(self, start_pos, player_bullets, bullet_group, direction, *groups):
        super().__init__(groups)

        self.images_idle = [py.image.load("my sprites/enemy3/enemy3 idle0.png"),
                                py.image.load("my sprites/enemy3/enemy3 idle1.png"),
                                py.image.load("my sprites/enemy3/enemy3 idle2.png"),
                                py.image.load("my sprites/enemy3/enemy3 idle3.png"),
                                py.image.load("my sprites/enemy3/enemy3 idle4.png"),]

        self.images_death = [py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion0.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion1.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion2.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion3.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion4.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion5.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion6.png"),(128, 128)), False, True),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion7.png"),(128, 128)), False, True),  
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/death animation/explosion8.png"),(128, 128)), False, True),]
        
        self.image = py.transform.scale(self.images_idle[0], (64,64))
        self.rect = self.image.get_rect()

        self.direction = direction

        self.pos = py.Vector2(start_pos[0], start_pos[1])

        self.bullets = bullet_group
        self.player_bullets = player_bullets

        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.hp = 3
        self.invinc_cd = 0
        self.death_timer = 135
        self.cooldown = 0
        self.animation_cooldown = 0
        self.move_cooldown = 0

        self.past_states = {"moving" : True, "shooting": False, "dead" : False}
        self.frame = 0

        self.shoot_sfx = py.mixer.Sound("my sounds/sound effects/bullet shot 2.wav")
        self.explosion_sfx = py.mixer.Sound("my sounds/sound effects/explosion 1.wav")

    
    def draw(self, display):
        display.blit(self.image, self.pos)
    

    def state_machine(self, hit, seconds):
        self.states["shooting"] = False
        self.states["dead"] = False
        self.cooldown -= 1 * seconds
        self.animation_cooldown -= 1 * seconds
        self.invinc_cd -= 1 * seconds
        self.move_cooldown -= 1 * seconds
        shoot_today = 1
        self.shoot_sfx.set_volume(G.sfx_volume * 0.8)

        if hit == True and self.invinc_cd <= 0:
            self.invinc_cd = 20
            self.hp -= 1
        
        if self.hp <= 0:
            self.states["dead"] = True
            if self.past_states["dead"] == False:
                self.frame = 0
                self.direction = 0
                self.explosion_sfx.set_volume(G.sfx_volume)
                self.explosion_sfx.play()
            self.death_timer -= 1

            if self.animation_cooldown <= 0:
                self.animation_cooldown = 15
                self.frame += 1
                if self.frame > len(self.images_death) - 1:
                    self.frame = 0

                self.image = self.images_death[self.frame]
                self.rect = self.image.get_rect()
                self.rect.x,self.rect.y = self.pos.x, self.pos.y
                self.frame += 1
            
            self.past_states = self.states
            self.past_states["dead"] = True
            return
        
        if self.cooldown <= 0:
            shoot_today = random.randint(1, 5)
        if self.move_cooldown <= 0:
            self.states["moving"] = False

        if shoot_today == 5:
            B.Bullet(((self.pos.x - 32), (self.pos.y - 32)), (0,1), "my sprites/bullets/bullet4.png",self.bullets)
            self.shoot_sfx.play()
            self.cooldown = 120
        if shoot_today == 4:
            self.states["moving"] = True
            self.move_cooldown = 80
            if self.direction == 1:
                self.direction = -1
            else:
                self.direction = 1
            B.Bullet(((self.pos.x - 32), (self.pos.y - 32)), (0,1), "my sprites/bullets/bullet4.png",self.bullets)
            self.shoot_sfx.play()
            self.cooldown = 120

        ######################

        if self.animation_cooldown <= 0:
            self.animation_cooldown = 20

            if self.frame > len(self.images_idle) - 1:
                self.frame = 0
            
            self.image = py.transform.scale(self.images_idle[self.frame], (64,64))
            self.rect = self.image.get_rect()
            self.rect.x,self.rect.y = self.pos.x, self.pos.y
            self.frame += 1
        
        self.past_states = self.states

    def collision_test(self):
        hit = None
        hurt = False
        for sprite in self.player_bullets:
            hit = py.sprite.collide_mask(self, sprite)
            if hit:
                hurt = True
                self.player_bullets.remove(sprite)
                del sprite
                break
        
        return hurt


    def move(self):
        if self.states["moving"]:
            self.pos.x += 1 * self.direction
            self.rect.x = self.pos.x
        
        hit = self.collision_test()
        return hit

    def update(self, seconds):
        hit = self.move()
        self.state_machine(hit, seconds)

        for sprite in self.bullets:
            if sprite.live <= 0:   
                self.bullets.remove(sprite)
                del sprite

            elif sprite.pos.y > py.display.get_window_size()[1] or sprite.pos.x > py.display.get_window_size()[0]:
                self.bullets.remove(sprite)
                del sprite
