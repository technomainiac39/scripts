import pygame as py


class CustomCursor(py.sprite.Sprite):

    def __init__(self, *groups):
        super().__init__(groups)
        self.normImage = py.image.load("my sprites/cursor/cursor.png")
        self.clickImage = py.image.load("my sprites/cursor/clicked.png")

        self.image = py.transform.scale(self.normImage, (32, 32))
        self.rect = self.image.get_rect()
        self.pos = self.rect.center

        self.clicked_pt1 = False
        self.clicked = False

    def draw(self, display):
        display.blit(self.image, self.pos)

    def update(self):
        mouse = py.mouse.get_pressed()

        if self.clicked_pt1 == False:
            self.clicked = False
        
        if mouse[0]:
            if self.clicked_pt1 == False:
                self.clicked_pt1 = True
                self.image = py.transform.scale(self.clickImage, (32, 32))

        else: 
            if self.clicked_pt1 == True:
                self.clicked = True
                self.clicked_pt1 = False
                self.image = py.transform.scale(self.normImage, (32, 32))

        self.pos = py.Vector2(py.mouse.get_pos()[0], py.mouse.get_pos()[1])
        self.rect.topleft = self.pos
