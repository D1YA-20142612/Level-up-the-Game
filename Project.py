import random
import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

s1 = pygame.sprite.Sprite()
s1.image = pygame.Surface((60, 60))
s1.image.fill((255, 0, 0))
s1.rect = s1.image.get_rect(center=(130, 150))

s2 = pygame.sprite.Sprite()
s2.image = pygame.Surface((60, 60))
s2.image.fill((0, 0, 255))
s2.rect = s2.image.get_rect(center=(270, 150))

group = pygame.sprite.Group(s1, s2)

COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COLOR_EVENT, 1500)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == COLOR_EVENT:
            c1 = random.choice([(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)])
            c2 = random.choice([(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)])
            s1.image.fill(c1)
            s2.image.fill(c2)

    screen.fill((255, 255, 255))
    group.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()