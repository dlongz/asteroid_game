import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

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
    
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable, drawable)
    AsteroidField.containers = (updatable)
    
    asteroid_field = AsteroidField()
    
    player = Player((SCREEN_WIDTH/2),(SCREEN_HEIGHT/2))
    
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        
        
        # player.update(dt)
        updatable.update(dt)
        
        for asteroid in asteroids:
            if asteroid.collision(player):
                sys.exit("Game Over!")
        
        screen.fill((0, 0, 0))  # Fill the screen with black
        
        # player.draw(screen)
        for player in drawable:
            player.draw(screen)
        
        pygame.display.flip()
        dt = (clock.tick(60))/1000
    
    

if __name__ == "__main__":
    main()
