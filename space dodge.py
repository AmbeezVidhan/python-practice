import pygame
import time
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space DOdge") #name of game 

BG = pygame.transform.scale(pygame.image.load("bg.jpg.webp"),(WIDTH, HEIGHT))

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60

def draw(Player):
    WIN.blit(BG, (0, 0))

    pygame.draw.rect(WIN, "red", Player)

    pygame.display.update()

def main():
    run = True

    player = pygame.Rent(200,HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_WIDTH)

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        draw(Player)  

    pygame.quit()       

if __name__=="__main__":     
    main()