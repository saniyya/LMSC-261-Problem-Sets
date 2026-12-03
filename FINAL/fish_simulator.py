# Fish Simulator

import pygame

# Pygame setup
pygame.init()
running = True
dt = 0
clock = pygame.time.Clock()

# Music
pygame.mixer.music.load("Mars_Under_Water.mp3")
pygame.mixer.music.play(-1)

# Defining the fish and it's ability to wrap around the screen
class FishWrapping(pygame.sprite.Sprite):
    _dx: int
    def __init__(self, image: pygame.Surface, x:int, y:int) -> None:
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self._dx = 5

    def update(self, screen: pygame.Surface) -> None:
        self.rect.centerx += self._dx
        if self.rect.left >= screen.get_width():
            self.rect.right = 0

# Making the window
def make_window(width: int, height: int, caption: str) -> pygame.Surface:
    screen: pygame.Surface
    screen = pygame.display.set_mode((2560, 720))
    caption = "Fish Simulator!"
    pygame.display.set_caption(caption)
    return screen

def main() -> None:
    screen: pygame.Surface
    background: pygame.Surface
    caption: str = "Fish Simulator!"
    x: int = 0
    y: int = 10
    dx: int = 5

# Defining Variables
width = 2560
height = 720
x = 0
y = 10
screen = make_window(2560, 720, "Fish Simulator!")
background = pygame.image.load("under_da_water.jpg").convert()
background = pygame.transform.scale(background, (width, height))
screen.blit(background,(0,0))
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
fih = pygame.image.load("fih.png").convert_alpha()
fish_wrapping = FishWrapping(fih, x, y)
fish_group = pygame.sprite.Group(fish_wrapping)

while running:
    # This is what happens when the player exits the game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # This makes sure the fish doesn't leave a snail trail
    fish_group.clear(screen, background)
    fish_group.update(screen)
    fish_group.draw(screen)

    # This makes the game appear on your screen
    pygame.display.flip()

    # This limits FPS to 60
    dt = clock.tick(60) / 1000

pygame.quit()