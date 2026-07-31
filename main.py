import pygame
import sys
pygame.init()
pygame.mixer.init()
import pygame
import sys
pygame.init()
pygame.mixer.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Python Background and Sound Example")
raw_background = pygame.image.load("background.jpg")
background_image = pygame.transform.scale(raw_background, (SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(background_image, (0, 0))
    pygame.display.update()

pygame.mixer.music.stop()
pygame.quit()
sys.exit()
