import math
import pygame

# базовые константы
WIDTH = 1600
HEIGHT = 900

FPS = 60

# настройки игрока
PLAYER_POS = (1.5, 1.5)
PLAYER_ROT_SPEED = 0.004
PLAYER_SIZE = 60

# настройка видимости игрока
PLAYER_FOV = math.pi / 3
RAYS_NUM = WIDTH // 2
DELTA_ANGLE = PLAYER_FOV / RAYS_NUM
MAX_DEPTH = 25

all_sprites = pygame.sprite.Group()
horizontal_borders = pygame.sprite.Group()
vertical_borders = pygame.sprite.Group()
water = pygame.sprite.Group()
