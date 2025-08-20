import pygame, sys
pygame.init()
screen = pygame.display.set_mode((500,500))
pygame.display.set_caption("rectangles")
screen.fill("white")


class Rect:
    def __init__(self,clr,x,y,w,h):
        self.surface = screen
        self.rectcolour = clr
        self.x = x
        self.y = y
        self.w = w
        self.h = h
    def draw(self):
        pygame.draw.rect(self.surface,self.rectcolour,pygame.Rect(self.x,self.y,self.w,self.h))
    def grow(self):
        self.w+=10
        self.h+=10
        pygame.draw.rect(self.surface,self.rectcolour,pygame.Rect(self.x,self.y,self.w,self.h))
greenrect = Rect("green",50,50,100,100)
greenrect.draw()

redrect = Rect("red",200,200,200,200)
redrect.draw()
bluerect = Rect("blue",350,350,300,300)
bluerect.draw()
pygame.display.update()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        if event.type == pygame.MOUSEBUTTONUP:
            screen.fill("white")
            greenrect.grow()
            pygame.display.update()
    