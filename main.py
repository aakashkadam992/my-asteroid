import pygame
from logger import log_state, log_event
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
import sys



def main():
    pygame.init()
    cl = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    

    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    af = AsteroidField()

    pl = Player(SCREEN_WIDTH/ 2, SCREEN_HEIGHT/ 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for i in asteroids:
            if i.collides_with(pl):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for m in asteroids:
            for n in shots:
                if m.collides_with(n):
                    log_event("asteroid_shot")
                    m.split()
                    n.kill()

        screen.fill("black")
        
        #drawable.draw(screen)
        #for i in updatable:
        #    print(i)
        for j in drawable:
            j.draw(screen)
        #pl.update(dt)
        #pl.draw(screen)
        
        pygame.display.flip()
        dt = cl.tick(60) / 1000
         
        
    

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
