import sys
import pygame
from constants import *
from player import Player
from shot import Shot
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
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    
    asteroid_field = AsteroidField()
    
    player = Player((SCREEN_WIDTH/2),(SCREEN_HEIGHT/2))
    
    # Debug: Check which groups the player belongs to
    # print(f'Player groups: {player.groups()}')
    # print(f'Asteroids group contains: {len(asteroids)}')
    for obj in asteroids:
        print(f' - {type(obj).__name__}')
    
    dt = 0
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # print(f'Player Radius: {player.radius}')
        # player.update(dt)
        updatable.update(dt)
        
        # Debug: Check asteroid count after each update
        # print(f"Frame update - Asteroids: {len(asteroids)}, Updatable: {len(updatable)}, Drawable: {len(drawable)}")
        
        for asteroid in asteroids:
            for bullet in shots:
                if asteroid.collision(bullet):
                    asteroid.split()
                    bullet.kill()
            # distance = asteroid.position.distance_to(player.position)
            # collision_threshold = asteroid.radius + player.radius
            if asteroid.collision(player):
                # print(f'Distance less than or equal to: {asteroid.collision(player)}')
                # print(f'Collision! Distance = {distance:.2f}, Threshhold: {collision_threshold}')
                # print(f'Asteroid pos: {asteroid.position}, Player pos: {player.position}')
                # print(f'Asteroid radius: {asteroid.radius}, Player radius: {player.radius}')
                print("Game Over!")
                sys.exit(1)
            
            
        
        screen.fill((0, 0, 0))  # Fill the screen with black
        
        # player.draw(screen)
        for drawable_object in drawable:
            drawable_object.draw(screen)
        
        pygame.display.flip()
        dt = (clock.tick(60))/1000
    
    

if __name__ == "__main__":
    main()
