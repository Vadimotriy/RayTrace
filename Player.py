import math

from Constants import *


class Player:  # класс игрока
    def __init__(self, game):  # инициализация
        self.game = game
        self.x, self.y = PLAYER_POS
        self.angle = 0

    def move(self):  # передвижение
        keys = pygame.key.get_pressed()  # передвижение клавишами

        if keys[pygame.K_LEFT]:
            self.angle -= PLAYER_ROT_SPEED * self.game.delta
        if keys[pygame.K_RIGHT]:
            self.angle += PLAYER_ROT_SPEED * self.game.delta
        self.angle %= 2 * math.pi

    def draw(self):  # тестовая отрисовка
        pygame.draw.circle(self.game.screen, '#00FF00', (self.x * 100, self.y * 100), 10)

    def update(self):  # обновление данных
        self.move()

    def check_wall(self, move_x, move_y):  # проверка стены
        def check(x, y):  # мини-функция для проверки стены
            return True if (int(y), int(x)) not in self.game.map.walls else False

        scale = PLAYER_SIZE / self.game.delta
        if check(int(self.x + move_x * scale), self.y):
            self.x += move_x
        if check(self.x, int(self.y + move_y * scale)):
            self.y += move_y

    def pos(self):  # координата точная
        return self.x, self.y

    def floor_pos(self):  # координата клетки
        return int(self.x), int(self.y)


class Light(pygame.sprite.Sprite):
    def __init__(self, game, size=15):
        self.game = game
        super().__init__(all_sprites)
        self.image = pygame.Surface((size, size))
        self.image.fill('#ffe100')
        self.rect = pygame.Rect(1000, 300, size, size)
        self.max = size

    def move_x(self, a=1):
        if 60 < self.rect.x + 10 * a < 1540:
            self.rect.x += 10 * a

    def move_y(self, a=1, max=840):
        if 50 < self.rect.y + 10 * a < max:
            self.rect.y += 10 * a

    def run(self, pos):
        state = True
        x, y = pos
        a = abs(self.rect.x - x)
        b = abs(self.rect.y - y)
        c = math.sqrt(a ** 2 + b ** 2)
        pad = math.degrees(math.asin(a / c))

        dy = 5
        dx = (5 * a) / b
        if dx > self.max:
            razn = dx / self.max
            dx /= razn
            dy /= razn

        if self.rect.x > x:
            dx = -dx
        dx, dy = round(dx), round(dy)
        self.draw_time(round(pad))
        while self.rect.colliderect((0, 0, 1600, 900)):
            self.rect.x += dx
            self.rect.y += dy

            if self.max == 15:
                if pygame.sprite.spritecollideany(self, horizontal_borders):
                    dy = -dy
                if pygame.sprite.spritecollideany(self, vertical_borders):
                    dx = -dx
            else:
                if pygame.sprite.spritecollideany(self, water) and state:
                    mn = 1 if dx >= 0 else -1
                    beta = math.degrees(math.sin(math.radians(pad)) / 1.334)
                    self.draw_beta(round(beta))

                    bc = 450 * math.sin(math.radians(beta))
                    k = 450 / dy
                    dx = (bc / k) * mn
                    state = False

            all_sprites.draw(self.game.screen)
            pygame.display.flip()

    def draw_time(self, alpha):  # отрисовка угла
        font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', 20)
        text = font.render(f'Угол падения = +-{str(alpha)}', True, '#00BB00')
        self.game.screen.blit(text, (1200, 50))

    def draw_beta(self, alpha):  # отрисовка угла
        font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', 20)
        text = font.render(f'Угол преломления = +-{str(alpha)}', True, '#00BB00')
        self.game.screen.blit(text, (1200, 90))
