import pygame as py

class HpBar(py.sprite.Sprite):
    
    def __init__(self, start_pos, hp,*groups):
        super().__init__(groups)
        self.images = [py.transform.scale(py.image.load("my sprites/hp bar/hp bar-0hp.png"), (192, 192)),
                        py.transform.scale(py.image.load("my sprites/hp bar/hp bar-1hp.png"), (192, 192)),
                        py.transform.scale(py.image.load("my sprites/hp bar/hp bar-2hp.png"), (192, 192)),
                        py.transform.scale(py.image.load("my sprites/hp bar/hp bar-3hp.png"), (192, 192)),
                        py.transform.scale(py.image.load("my sprites/hp bar/hp bar-4hp.png"), (192, 192)),
                        py.transform.scale(py.image.load("my sprites/hp bar/hp bar-5hp.png"), (192, 192))]

        self.pos = py.Vector2(start_pos[0], start_pos[1])
        self.image = self.images[hp]
        self.rect = self.image.get_rect()
        self.rect.center = self.pos

    def draw(self, display):
        display.blit(self.image, self.pos)

    def update(self, hp):
        self.image = self.images[hp]