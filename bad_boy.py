import pygame as py
import math
import random
import os

import bullets as B

#This bad boy is the boss class 
#it actually functions similarly to a scene and how it spawns waves when its attacking
#by that i mean it makes use of wave part counts and stuff

class Boss(py.sprite.Sprite):

    def __init__(self, start_pos, player ,player_bullets,bulletGroup,*groups):
        super().__init__(groups)

        self.images_idle = [py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle00.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle01.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle02.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle03.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle04.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle05.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle06.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle07.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle08.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle09.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle10.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle11.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle12.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle13.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle14.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle15.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle16.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle17.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle18.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle19.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle20.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle21.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle22.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle23.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle24.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle25.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle26.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle27.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle28.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle29.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle30.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle31.png"),(128, 128)), False, False),
                            py.transform.flip(py.transform.scale(py.image.load("my sprites/boss1/boss idle32.png"),(128, 128)), False, False),]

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

        self.hp = 100
        self.invinc_cd = 0
        self.death_timer = 105

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.player_bullets = player_bullets
        self.player = player
        self.last_player_pos = py.Vector2(0,0)
        self.bullets = bulletGroup
        self.animation_cooldown = 0


        self.states = {"moving" : True, "shooting": False, "dead" : False}
        self.past_states = {"moving" : True, "shooting": False, "dead" : False}
        self.frame = 0

        self.attack_type = 0
        self.attack_cd = 0
        self.attack_pt_count = 0
        self.attack_pt_cd = 0

        print(self.states["shooting"])

    def draw(self, display):
        display.blit(self.image, self.pos)

    def spawn_bullets(self):
        if self.attack_type == 1:
            self.attack_pt_count += 1
            if self.attack_pt_count == 1:
                B.Bullet((self.pos.x, (self.pos.y + 156)), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_cd = 160
                self.attack_pt_cd = 10
            elif self.attack_pt_count < 10:
                B.Bullet((self.pos.x, (self.pos.y + 156)), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_pt_cd = 10
            else:
                self.states["shooting"] = False
        
        elif self.attack_type == 2:
            self.attack_pt_count += 1
            if self.attack_pt_count == 1:
                B.Bullet((10, 100), (1,0), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((10, 300), (1,0), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((10, 500), (1,0), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_pt_cd = 40
                self.attack_cd = 340
            elif self.attack_pt_count == 2:
                B.Bullet((100, 10), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((300, 10), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((500, 10), (0,1), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_pt_cd = 40
            elif self.attack_pt_count == 3:
                B.Bullet((500, 100), (-1,0), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((500, 300), (-1,0), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((500, 500), (-1,0), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_pt_cd = 40
            elif self.attack_pt_count == 4:
                B.Bullet((100, 500), (0,-1), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((300, 500), (0,-1), "my sprites/bullets/bullet4.png", self.bullets)
                B.Bullet((500, 500), (0,-1), "my sprites/bullets/bullet4.png", self.bullets)
                self.attack_pt_cd = 40
            else:
                self.states["shooting"] = False
        
        elif self.attack_type == 3:
            self.attack_pt_count += 1
            if self.attack_pt_count == 1:
                B.SineBullet((10, 100),"my sprites/bullets/bullet2.png", "H", (1,0), self.bullets)
                B.SineBullet((10, 300), "my sprites/bullets/bullet2.png", "H", (1,0), self.bullets)
                B.SineBullet((10, 500), "my sprites/bullets/bullet2.png", "H", (1,0), self.bullets)
                self.attack_cd = 260
                self.attack_pt_cd = 40
            elif self.attack_pt_count == 2:
                 B.SineBullet((500, 10), "my sprites/bullets/bullet2.png", "H", (-1,0), self.bullets)
                 B.SineBullet((500, 200), "my sprites/bullets/bullet2.png", "H", (-1,0), self.bullets)
                 B.SineBullet((500, 400), "my sprites/bullets/bullet2.png", "H", (-1,0), self.bullets)
                 self.attack_pt_cd = 40
            else:
                self.states["shooting"] = False
        
        elif self.attack_type == 4:
            self.attack_pt_count += 1
            if self.attack_pt_count == 1:
                B.CircleBullet((164, 64 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)         #when you need to make a circle going around a point the maths is
                B.CircleBullet((476, 228 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)         # x-axis: 0 + (radius + size of bullet) (in this case 640 - 100 + 64)
                B.CircleBullet((164, 412 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)         # y-axis: if you are going to hit bottom of screen its: screen height - (radius + 2*size of bullet) (in this case 640 - 100 + 128) 
                B.CircleBullet((476, 550 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)         # if not worried about hitting bottom of screen: 0 + (radius + size of bullet) (in this case 640 + 100 + 64
                self.attack_cd = 400
                self.attack_pt_cd = 20
            elif self.attack_pt_count <= 17:
                B.CircleBullet((164, 64 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)
                B.CircleBullet((476, 228 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)
                B.CircleBullet((164, 412 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)
                B.CircleBullet((476, 550 ),"my sprites/bullets/bullet4.png", (1,0), self.bullets)
                self.attack_pt_cd = 20
            else:
                self.states["shooting"] = False

        elif self.attack_type == 5:
            self.attack_pt_count += 1
            if self.attack_pt_count == 1:
                B.Bullet((self.last_player_pos.x, 10), (0, 1), "my sprites/bullets/bullet2.png", self.bullets)
                B.Bullet((self.last_player_pos.x, 500), (0, -1), "my sprites/bullets/bullet2.png", self.bullets)
                self.attack_cd = 270
                self.attack_pt_cd = 20
            elif self.attack_pt_count <= 5:
                B.Bullet((self.last_player_pos.x, 10), (0, 1), "my sprites/bullets/bullet2.png", self.bullets)
                B.Bullet((self.last_player_pos.x, 500), (0, -1), "my sprites/bullets/bullet2.png", self.bullets)
                self.attack_pt_cd = 20
            elif self.attack_pt_count <= 10:
                B.Bullet((10, self.last_player_pos.y), (1,0), "my sprites/bullets/bullet2.png", self.bullets)
                B.Bullet((500, self.last_player_pos.y), (-1,0), "my sprites/bullets/bullet2.png", self.bullets)
                self.attack_pt_cd = 20
            else:
                self.states["shooting"] = False


    def make_attack(self):
        self.attack_type = random.randint(1,5) #set back to 4 !!!!
        self.last_player_pos.x, self.last_player_pos.y = self.player.pos.x, self.player.pos.y
        self.attack_pt_cd = 0
        self.attack_pt_count = 0
        self.states["shooting"] = True

    def state_machine(self, hit, seconds):

        self.states["moving"] = False
        self.attack_cd -= 1 * seconds
        self.attack_pt_cd -= 1 * seconds
        self.animation_cooldown -= 1 * seconds
        self.invinc_cd -= 1 * seconds
        shoot_today = 1

        if hit == True and self.invinc_cd <= 0:
            self.invinc_cd = 60
            self.hp -= 1
            print("enemy hurt" + str(self.hp))

        if self.hp <= 0:
            if self.past_states["dead"] == False:
                print("true")
                self.frame = 0
            self.states["dead"] = True
            self.death_timer -= 1

            if self.animation_cooldown <= 0:
                self.frame += 1
                self.animation_cooldown = 15
                if self.frame > len(self.images_death) - 1:
                    self.frame = 0
                    

                self.image = self.images_death[self.frame]
                print(self.frame)
            
            self.past_states = self.states
            return
        
        #####################
        if self.states["shooting"] == False:
            if self.attack_cd <= 0:
                self.make_attack()
            else:
                self.states["moving"] = True
        else:
            if self.attack_pt_cd <= 0:
                self.spawn_bullets()

        ######################

        if self.animation_cooldown <= 0:
            self.animation_cooldown = 5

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
                break
        
        return hurt


    def move(self, seconds):
        if self.states["moving"]:
            if self.pos.x > self.player.pos.x:
                self.pos.x -= 2 * seconds
            elif self.pos.x < self.player.pos.x:
                self.pos.x += 2
        
        hit = self.collision_test()
        return hit

    def update(self, seconds, player):
        self.player = player
        hit = self.move(seconds)
        self.state_machine(hit, seconds)

        for sprite in self.bullets:
            if sprite.live <= 0:   
                self.bullets.remove(sprite)
                del sprite

        if self.death_timer <= 0:
            return True

