import pygame
from constants import *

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
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))  # Fill the screen with black
        pygame.display.flip()
    
    

if __name__ == "__main__":
    main()
