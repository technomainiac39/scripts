import pygame as py
import bullets as B
import globals as G
import os

#the player class
# has a player controller which detects inputs
#what you play as
#makes bullets when it shoots 
#if it dies you lose

class Player(py.sprite.Sprite):

    def __init__(self, start_pos, playerBullets ,enemyBullets,*groups) -> None:
        super().__init__(groups)

        self.raw_image = py.image.load( os.path.join('my sprites', 'player default.png'))
        self.image = py.transform.scale(self.raw_image, (128,128))
        self.rect = self.image.get_rect()
        self.mask = py.mask.from_surface(self.image)


        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.states = {"left":False, "right":False, "up":False, "down":False, "shoot":False}

        self.bullets = playerBullets
        self.enemy_bullets = enemyBullets
        self.cooldown = 0

        self.hp = 5
        self.invinc_cd = 0

        self.shoot_sfx = py.mixer.Sound("my sounds/sound effects/player bullet.wav")
    
    def player_controller(self, seconds, hit):

        self.states = {"left":False, "right":False, "up":False, "down":False, "shoot":False}
        keys = py.key.get_pressed()
        self.cooldown -= G.player_reload * seconds
        self.invinc_cd -= G.player_invincible * seconds

        if hit == True and self.invinc_cd <= 0:
            self.invinc_cd = 60
            self.hp -= 1
            if self.hp < 0:
                self.hp = 0

        if keys[py.K_LEFT]:
            self.states["left"] = True

        elif keys[py.K_RIGHT]:
            self.states["right"] = True

        if keys[py.K_UP]:
            self.states["up"] = True

        elif keys[py.K_DOWN]:
            self.states["down"] = True

        if keys[py.K_z]:
            if self.cooldown <= 0:
                self.shoot_sfx.set_volume(G.sfx_volume)
                bullet = B.Bullet((self.pos.x - 16, self.pos.y - 16), (0,-1), "my sprites/bullets/bullet3.png",self.bullets )
                bullet = B.Bullet((self.pos.x + 16, self.pos.y - 16), (0,-1), "my sprites/bullets/bullet3.png",self.bullets )
                self.shoot_sfx.play()
                self.cooldown = 20
    
    def state_machine(self):
        pass
    
    def collision_test(self):
        hit = None
        hurt = False
        for sprite in self.enemy_bullets:
            hit = py.sprite.collide_mask(self, sprite)
            if hit:
                hurt = True
                self.enemy_bullets.remove(sprite)
                del sprite
                break
        
        return hurt
    
    def move(self, seconds):

        if self.states["right"]:
            self.pos.x += 5 * seconds
            if (self.pos.x + 95) > G.window.get_width():
                self.pos.x -= 5 * seconds
        
        elif self.states["left"]:
            self.pos.x -= 5 * seconds
            if self.pos.x < -32:
                self.pos.x += 5 * seconds
        
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y
        hit1 = self.collision_test()

        if self.states["up"]:
            self.pos.y -= 5 * seconds
            if self.pos.y < -32:
                self.pos.y += 5 * seconds

        elif self.states["down"]:
            self.pos.y += 5 * seconds
            if (self.pos.y + 95) > G.window.get_height():
                self.pos.y -= 5 * seconds

        self.rect.x = self.pos.x
        self.rect.y = self.pos.y
        hit2 = self.collision_test()

        if hit1 or hit2:
            return True
        return False

    def draw(self, display):
        display.blit(self.image, self.pos)

    def update(self, seconds):
        hit = self.move(seconds)
        self.player_controller(seconds, hit)
        

        for sprite in self.bullets:
            if sprite.live <= 0:   
                self.bullets.remove(sprite)
                del sprite

            elif sprite.pos.y < 0 or sprite.pos.x > py.display.get_window_size()[0] or sprite.pos.x < 0:
                self.bullets.remove(sprite)
                del sprite
