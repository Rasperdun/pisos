import pygame
import sys
import turtle

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}") 
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()

    font = pygame.font.Font(None, 40)   # None = шрифт по умолчанию, 36 = размер
    big_font = pygame.font.Font(None, 90)
    score = 0

    pygame.display.set_caption("Game made by Пердольф Пуклер")


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    fon = pygame.image.load("comsos.jpg")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    rect3 = fon.get_rect()
    
    
    
    asteroidfield = AsteroidField()

    clock = pygame.time.Clock()
    dt = 0.0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        dt = clock.tick(60) / 1000
        screen.blit(fon, rect3)
        
        
        updatable.update(dt)
        
        
        asteroid_list = asteroids.sprites()
        for i, aster in enumerate(asteroid_list):
            for aster2 in asteroid_list[i + 1:]:
                if aster.collides_with(aster2):
                    log_event("aster_bump")
                    delta = aster.position - aster2.position
                    if delta.length() == 0:
                        delta = pygame.Vector2(1, 0)
                    push = delta.normalize() * (aster.radius + aster2.radius - delta.length()) / 2
                    aster.position += push
                    aster2.position -= push
                    Asteroid.bounce_off(aster, aster2)


            if aster.collides_with(player):
                text = big_font.render("ПРОИГРАЛ, ВЯЛЫЙ ПИСЮН", True, "white")
                rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
                screen.blit(text, rect)
                pygame.display.flip()     
                pygame.time.wait(2000)
                sys.exit()

            for shot in shots:
                if aster.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    aster.split()
                    score += 5



        for drawing in drawable:
            drawing.draw(screen)

        text1 = font.render(f"dt: {dt}", True, "white")
        text2 = font.render(f"Хуёвый счёт: {score}", True, "white")
        rect2 = text2.get_rect(center=(SCREEN_WIDTH / 2, 50))
        screen.blit(text1, (10, 10))
        screen.blit(text2, rect2)

        if score >= 100:
            text = big_font.render("ЛУЧШИЙ ПИСЮН ВСЕЛЕННОЙ", True, "white")
            rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
            screen.blit(text, rect)
            pygame.display.flip()      # ВАЖНО: показать надпись до ожидания
            pygame.time.wait(4000)     # миллисекунды
            sys.exit()

            
        pygame.display.flip()
    

if __name__ == "__main__":
    main()
