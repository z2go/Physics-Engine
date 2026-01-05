import math


class Line:
    def __init__(self, start_pos, end_pos):
        self.start_pos = [start_pos[0],start_pos[1]]
        self.end_pos = [end_pos[0],end_pos[1]]

        rise =  start_pos[1]-end_pos[1]
        run = start_pos[0]-end_pos[0]

        slope = rise/run

        x_term = -slope
        y_term = 1

        denominator = math.sqrt(x_term**2+y_term**2)

        x_term /= denominator
        y_term /= denominator

        self.normal = [x_term,y_term]

    def draw(self, screen):
        import pygame as pg

        pg.draw.line(screen,"Black",self.start_pos,self.end_pos,2)

    def distance_to_pt(self,pt):
        dot = self.normal[0]*pt[0]+self.normal[1]*pt[1]
        return dot
