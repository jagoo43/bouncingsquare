import pygame
import random

pygame.init()

spritecolorchange = pygame.USEREVENT + 1
bacgkroundcolorchange = pygame.USEREVENT + 2

BLUE = pygame.Color("blue")
LIGHTBLUE = pygame.Color("lightblue")
RED = pygame.Color("red")
YELLOW = pygame.Color("yellow")
MAGENTA = pygame.Color("magenta")
WHITE = pygame.Color("white")
ORANGE = pygame.Color("orange")

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundaryhit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundaryhit = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundaryhit = True

        if boundaryhit:
            pygame.event.post(pygame.event.Event(spritecolorchange))
            pygame.event.post(pygame.event.Event(bacgkroundcolorchange))

    def changecolor(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE]))

    def changebackgroundcolor(self):
        global bgcolor
        bgcolor = random.choice([BLUE, LIGHTBLUE, RED])


allspriteslist = pygame.sprite.Group()

sp1 = Sprite(WHITE, 20, 30)
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
allspriteslist.add(sp1)

screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Colorful Bounce")

bgcolor = BLUE
clock = pygame.time.Clock()
exit = False

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == spritecolorchange:
            sp1.changecolor()
        elif event.type == bacgkroundcolorchange:
            sp1.changebackgroundcolor()

    allspriteslist.update()
    screen.fill(bgcolor)
    allspriteslist.draw(screen)
    pygame.display.flip()
    clock.tick(240)

pygame.quit()
