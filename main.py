import pygame
from constants import *
from player import Player

'''
Video games are generally built using a game loop.
The simpliest game loop has 3 steps:
1. Check for player inputs
2. Update the game world
3. Draw the game to the screen
To create a good user experience, these 3 steps need 
to happen many times per second.
'''
def main():
    pygame.init()
    print("Starting Asteroids!")
    
    clock = pygame.time.Clock()
    dt = 0
    
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    player = Player((SCREEN_WIDTH/2),(SCREEN_HEIGHT/2))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))  # Fill the screen with black
        player.draw(screen)
        dt = (clock.tick(60))/1000
        pygame.display.flip()
    
    

if __name__ == "__main__":
    main()
