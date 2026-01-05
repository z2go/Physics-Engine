import math

import pygame as pg

from Ball import Ball
from Line import Line

pg.init()

screen_size = (1280,720) #Full Screen
screen = pg.display.set_mode(screen_size)
clock = pg.time.Clock()
running = True

balls = []
lines = []

def dot(a1, a2):
    val = 0
    for i in range(len(a1)):
        val += a1[i]*a2[i]
    return val


def tick():
    for ball in balls:
        if ball.type == "Ball":
            if ((ball.position[0] < ball.radius and ball.velocity[0] < 0) or
                    (screen_size[0] - ball.position[0] < ball.radius and ball.velocity[0] > 0)):
                ball.velocity[0] *= -1

            #Chekcs if ball is next to walls
            if ((ball.position[1] < ball.radius and ball.velocity[1] < 0) or
                    (screen_size[1] - ball.position[1] < ball.radius and ball.velocity[1] > 0)):
                ball.velocity[1] *= -1

            for line in lines:
                if dot(ball.position, line.normal) < ball.radius:
                    theta = math.acos((dot(ball.velocity,line.normal)/(ball.get_speed()*1)))
                    theta = max(theta,math.pi-theta)
                    pass

            ball.move()


balls.append(Ball([screen_size[0]/2,screen_size[1]/2],[3,3],40))
lines.append(Line([100,0],[300,200]))

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    tick()
    screen.fill("white")
    for ball in balls:
        ball.draw(screen)

    for line in lines:
        line.draw(screen)

    pg.display.flip()
    clock.tick(60)


pg.quit()
