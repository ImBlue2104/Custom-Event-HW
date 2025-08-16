#import modules
import pygame
import random

#initialize pygame module
pygame.init()

#custom user event
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1

#define vars
SCREEN_SIDE = 700

#Colors:
BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color("lightblue")
DARKBLUE = pygame.Color("darkblue")
YELLOW = pygame.Color("yellow")
MAGENTA = pygame.Color("magenta")
ORANGE = pygame.Color("orange")
WHITE = pygame.Color("white")

#set screen
screen = pygame.display.set_mode((SCREEN_SIDE,SCREEN_SIDE))
pygame.display.set_caption(("Two Color Changing Sprites"))
screen.fill(LIGHTBLUE)

#Sprite Class
class Sprite(pygame.sprite.Sprite): 
    def __init__(self, width,height, color):
        # Call to the parent class (Sprite) constructor
        super().__init__()
        # Create the sprite's surface with dimensions and color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        # Get the sprite's rect defining its position and size
        self.rect = self.image.get_rect()

    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE, DARKBLUE, BLUE]))

#Create Sprite group
all_sprites = pygame.sprite.Group()

sprite_1 = Sprite(70,100, DARKBLUE)
# Randomly position the sprite within the screen boundaries
sprite_1.rect.x = random.randint(0, 630)  
sprite_1.rect.y = random.randint(0, 600)  


sprite_2 = Sprite(70,100, BLUE)
# Randomly position the sprite within the screen boundaries
sprite_2.rect.x = random.randint(0, 630)  
sprite_2.rect.y = random.randint(0, 600)  

# Add the sprite to the group
all_sprites.add(sprite_1)
all_sprites.add(sprite_2)


pygame.time.set_timer(SPRITE_COLOR_CHANGE_EVENT, 500)  # event every 500 ms

running= True
clock = pygame.time.Clock()

# Main game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running= False
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sprite_1.change_color()
            sprite_2.change_color()


    screen.fill(LIGHTBLUE)
    all_sprites.draw(screen)

    pygame.display.flip()
    clock.tick(240)

pygame.quit()