import pygame, random
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("oops")

while True:
    pygame.draw.rect(screen,"purple",(100,100,100,100))
    pygame.display.update()