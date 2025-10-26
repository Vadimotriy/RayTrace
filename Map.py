from Constants import *


def load_level(name):  # загрузка уровня из txt файла
    with open(name) as file:
        map_level = map(lambda x: list(map(int, list(x))), file.read().split('\n'))
    return list(map_level)


class Map:  # класс карты
    texture_wall = pygame.transform.scale(pygame.image.load('Data/Sprites/wall_3.jpg'), (100, 100))

    def __init__(self, game, name):  # инициализация
        self.game = game
        self.map = load_level(name)
        self.walls = self.get_map()

    def get_map(self):  # поиск стен
        walls = []
        for row in range(len(self.map)):
            for column in range(len(self.map[0])):
                if self.map[row][column]:
                    walls.append((row, column))
        return walls

    def draw_texture(self):
        pygame.draw.rect(self.game.screen, '#666666', (0, 0, 1600, 900))
        for column, row in self.walls:
            self.game.screen.blit(Map.texture_wall, (row * 100, column * 100))


class Border(pygame.sprite.Sprite):
    def __init__(self, x1, y1, x2, y2):
        super().__init__(all_sprites)
        if x1 == x2:
            self.add(vertical_borders)
            self.image = pygame.Surface([10, y2 - y1])
            self.rect = pygame.Rect(x1, y1, 10, y2 - y1)
        else:
            self.add(horizontal_borders)
            self.image = pygame.Surface([x2 - x1, 10])
            self.rect = pygame.Rect(x1, y1, x2 - x1, 10)
        self.image.fill('#b5f4fd')


class Water(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(water)
        self.image = pygame.image.load('Data/Sprites/water.jpg')
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = 50, 450
