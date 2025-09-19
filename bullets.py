from ast import Global
import pygame as py
import os
import math

# the base class of all bullets
# this default bullet can move in a straight line in any of the eight main directions (includes the diagonals)

class Bullet(py.sprite.Sprite):

    raw_image = py.image.load("my sprites/player default.png")
    image = py.transform.scale(raw_image, (128,128))
    rect = image.get_rect()

    def __init__(self, start_pos,move_dir,image="my sprites/player default.png",*groups):
        super().__init__(groups)

        self.raw_image = py.image.load(image)
        self.image = py.transform.scale(self.raw_image, (128,128))
        self.rect = self.image.get_rect()

        self.mask = py.mask.from_surface(self.image)

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

        self.move_direction = py.Vector2(move_dir[0], move_dir[1])

        if self.move_direction.x == 1:
            if self.move_direction.y > 0:
                self.image = py.transform.rotate(self.image, 135)
            elif self.move_direction.y < 0:
                self.image = py.transform.rotate(self.image, 45)
            else:
                self.image = py.transform.rotate(self.image, 90)

        elif self.move_direction.x == -1:
            if self.move_direction.y > 0:
                self.image = py.transform.rotate(self.image, 225)
            elif self.move_direction.y < 0:
                self.image = py.transform.rotate(self.image, 315)
            else:
                self.image = py.transform.rotate(self.image, 270)
        
        elif self.move_direction.x == 0:
            if self.move_direction.y > 0:
                self.image = py.transform.rotate(self.image, 180)
            elif self.move_direction.y < 0:
                self.image = py.transform.rotate(self.image, 0)


        self.live = 120

    def move(self, seconds):
        self.pos += 5 * self.move_direction * seconds
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

    def draw(self, window):
        window.blit(self.image, self.pos)

    def update(self, seconds):
        self.move(seconds)

        self.live -= 1

# a child of the bullet class that moves in a sine wave

class SineBullet(Bullet):

    
    
    def __init__(self, start_pos, image,VorH, move_dir, *groups):
        dummy_move_dir = (0,0)
        super().__init__(start_pos, dummy_move_dir, image,  *groups)

        self.raw_image = py.image.load(image)
        self.image = py.transform.scale(self.raw_image, (128,128))

        self.type = "sin"

        self.degree = self.pos.x
        self.move_direction = VorH
        self.move_dir = py.Vector2(move_dir[0], move_dir[1])

        self.live = 600

    def move(self, seconds):
        if self.move_direction == "H":
            self.degree += .25 * self.move_dir.x 
            self.pos.x += 1 * self.move_dir.x     

            self.pos.y += (5 * math.sin(.25 * self.degree))
            self.rect.x = self.pos.x
            self.rect.y = self.pos.y

        elif self.move_direction == "V":
            self.degree += 1 * self.move_dir.y
            self.pos.y += 1 * self.move_dir.x * seconds

            self.pos.x += (10 * math.sin(.25 * self.degree))
            self.rect.x = self.pos.x
            self.rect.y = self.pos.y


    def update(self, seconds):
        self.move(seconds)

        self.live -= 1

# a child of the bullet class that moves in a cosine wave

class CosBullet(Bullet):

    def __init__(self, start_pos, image, VorH ,move_dir, *groups):
        dummyMoveDir = (0,0)
        super().__init__(start_pos, image,dummyMoveDir, *groups)

        self.raw_image = py.image.load(image)
        self.image = py.transform.scale(self.raw_image, (128,128))

        self.type = "cos"

        self.degree = self.pos.x
        self.move_direction = VorH
        self.move_dir = py.Vector2(move_dir[0], move_dir[1])

    def move(self, seconds):
        if self.move_direction == "H":
            self.degree += .25 * self.move_dir.x 
            self.pos.x += 1 * self.move_dir.x     

            self.pos.y += (5 * math.cos(.25 * self.degree))
            self.rect.x = self.pos.x
            self.rect.y = self.pos.y

        elif self.move_direction == "V":
            self.degree += .25 * self.move_dir.y
            self.pos.y += 1 * self.move_dir.x * seconds

            self.pos.x += (10 * math.cos(.25 * self.degree))
            self.rect.x = self.pos.x
            self.rect.y = self.pos.y


    def update(self, seconds):
        self.move(seconds)
        print(self.pos)

        self.live -= 1

# a child of the bullet class that moves in a circle

class CircleBullet(Bullet):

    def __init__(self, start_pos,image,move_dir, *groups):
        dummyMoveDir = (0,0)
        super().__init__(start_pos,dummyMoveDir, image, *groups)

        self.raw_image = py.image.load(image)
        self.image = py.transform.scale(self.raw_image, (128,128))

        self.type = "circle"
        self.live = 400

        self.degree = self.pos.x
        self.move_dir = py.Vector2(move_dir[0], move_dir[1])

    def move(self, seconds):

        self.degree += 0.02 
        #the first number is the radius
        #the second number controls the speed      (0.02 makes a semi circle with the live being at 3)
        self.pos.x += 100 * 0.02 * math.cos(self.degree + math.pi/2)
        self.pos.y -= 100 * 0.02 * math.sin(self.degree + math.pi / 2)

        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

    def update(self, seconds):
        self.move(seconds)

        self.live -= 1

