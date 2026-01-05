class Ball:

    def __init__(self, pos, vel, radius):
        self.radius = radius
        self.velocity = vel
        self.position = pos
        self.type = "Ball"

    def move(self):
        self.position = [self.position[0]+self.velocity[0],self.position[1]+self.velocity[1]]

    def draw(self, screen):
        import pygame as pg
        pg.draw.circle(screen, "red", self.position,self.radius)

    def get_speed(self):
        import math
        return math.sqrt(self.velocity[0]**2+self.velocity[1]**2)
