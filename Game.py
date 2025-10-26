import sys
import time
import pygame.mixer

from Rendering import Raytracing
from Map import Map, Border, Water
from Player import Player, Light
from Constants import *


def terminate():  # функция по выходу из игры
    pygame.quit()
    sys.exit()


class Button(pygame.sprite.Sprite):  # класс кнопок
    def __init__(self, spite_group, y, is_music=False, lines=None):  # инициализация
        super().__init__(spite_group)
        image = pygame.Surface((400, 70))
        image.fill('#AAAAAA')
        self.image = image

        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = 600, y
        self.music = is_music
        self.lines = lines
        if is_music:
            self.draw()

    def update(self, pos):  # обновление
        if self.rect.collidepoint(pos):  # использование collide
            if self.music:
                self.draw()
            return True
        return False

    def draw(self):  # отрисовка линий на музыке
        if not self.lines:
            pygame.draw.line(self.image, '#FF0000', (0, 0), (400, 70), 5)
            pygame.draw.line(self.image, '#FF0000', (400, 0), (0, 70), 5)
        else:
            pygame.draw.rect(self.image, '#AAAAAA', (0, 0, 400, 70))
        self.lines = not self.lines


class Game:  # сама игра
    def __init__(self):  # инициализация
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT + 150))
        pygame.display.set_caption('Распространение света')
        pygame.mouse.set_visible(True)
        self.clock = pygame.time.Clock()

        self.level = 0
        self.delta = 1
        self.texturing = True

    def start_screen(self):  # стартовое окно
        background = pygame.transform.scale(pygame.image.load('Data/Sprites/background_start.jpg'), (WIDTH, 1050))
        self.screen.blit(background, (0, 0))

        font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', 20)
        text = [font.render('Начать', True, '#FFFFFF'),
                font.render('Настройки', True, '#FFFFFF')]

        button_play = pygame.sprite.Group()  # кнопка играть
        play_button = Button(button_play, 200 - 20)
        button_play.draw(self.screen)
        self.screen.blit(text[0], (WIDTH // 2 - text[0].get_width() // 2, 200))

        button_settings = pygame.sprite.Group()  # кнопка настройки
        settings_button = Button(button_settings, 300 - 20)
        button_settings.draw(self.screen)
        self.screen.blit(text[1], (WIDTH // 2 - text[1].get_width() // 2, 300))

        def load():  # функция по выгрузке интерфейса
            self.screen.blit(background, (0, 0))
            button_play.draw(self.screen)
            self.screen.blit(text[0], (WIDTH // 2 - text[0].get_width() // 2, 200))
            button_settings.draw(self.screen)
            self.screen.blit(text[1], (WIDTH // 2 - text[1].get_width() // 2, 300))

        while True:  # цикл
            for event in pygame.event.get():
                if event.type == pygame.QUIT:  # цикл
                    terminate()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if play_button.update(event.pos):  # переход к игре
                        return True

                    elif settings_button.update(event.pos):  # переход к настройкам
                        self.settings()
                        load()

            pygame.display.flip()
            self.clock.tick(FPS)

    def settings(self):
        background = pygame.transform.scale(pygame.image.load('Data/Sprites/background_start.jpg'), (WIDTH, 1050))
        self.screen.blit(background, (0, 0))

        font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', 30)
        info = [font.render('Управление', True, '#FFFFFF'),  # текст управления
                font.render('', True, '#FFFFFF'),
                font.render('На 1-2 локации:', True, '#FFFFFF'),
                font.render('Стрелки вправо и влево - повороты', True, '#FFFFFF'),
                font.render('ЛКМ - установить позицию', True, '#FFFFFF'),
                font.render('', True, '#FFFFFF'),
                font.render('На 3-5 локациях', True, '#FFFFFF'),
                font.render('Стрелки - перемещение', True, '#FFFFFF'),
                font.render('ЛКМ - запустить луч света', True, '#FFFFFF')]
        text = font.render('Текстуры', True, '#FFFFFF')
        pygame.draw.rect(self.screen, '#000000', (40, 40, info[3].get_width() + 20, 710))

        y = 50
        for i in info:  # вывод текста
            self.screen.blit(i, (50, y))
            y += 80

        while True:  # цикл
            for event in pygame.event.get():
                if event.type == pygame.QUIT:  # выход
                    terminate()
                if event.type == pygame.MOUSEBUTTONDOWN:  # возврат к стартовому окну при любом клике
                    return True

            pygame.display.flip()
            self.clock.tick(FPS)

    def new_game(self):  # запуск нового уровня
        self.level += 1

        if self.level < 3:
            self.map = Map(self, f'Data/Maps/level_{self.level}.txt')  # создание всех объектов
            self.player = Player(self)
            self.raytracing = Raytracing(self)
            self.run()
        elif self.level < 5:
            if self.level == 3:
                del self.map, self.player, self.raytracing
            if self.level == 4:
                all_sprites.remove(self.light), all_sprites.remove(self.border_hor)
                self.border_ver = Border(50, 50, 50, 850)

            self.border_hor = Border(50, 850, 1550, 850)
            self.light = Light(self)
            self.run_light()
        else:
            all_sprites.remove(self.light), all_sprites.remove(self.border_hor), all_sprites.remove(self.border_ver)
            vertical_borders.remove(self.border_ver), horizontal_borders.remove(self.border_hor)
            self.border_hor.kill(), self.border_ver.kill()

            self.light = Light(self, 5)
            self.water = Water()
            self.run_light(450)

    def run(self):  # цикл основной игры
        state = True
        self.button_next = pygame.sprite.Group()  # кнопка перехода
        self.next_button = Button(self.button_next, 950 - 10)
        while state:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    terminate()
                if event.type == pygame.MOUSEBUTTONDOWN:  # при клике левой кнопке мыши стрельба
                    if event.button == 1:
                        if self.next_button.update(event.pos):
                            state = False
                        else:
                            if event.pos[1] < 850:
                                x, y = event.pos[0] / 100, event.pos[1] / 100
                                if (math.floor(y), math.floor(x)) not in self.map.walls:
                                    self.player.x, self.player.y = x, y

            self.screen.fill('#000000')
            self.player.update()  # обновление всех классов

            self.map.draw_texture() if self.texturing else self.map.draw()
            self.raytracing.update()
            self.player.draw()
            self.next()

            pygame.display.flip()
            self.delta = self.clock.tick(FPS)

        # переход к новому уровню
        self.show_text('Переход на другую локацию', 50)
        self.new_game()

    def run_light(self, max=850):  # цикл основной игры
        state = True
        self.button_next = pygame.sprite.Group()  # кнопка перехода
        self.next_button = Button(self.button_next, 950 - 10)
        pygame.draw.rect(self.screen, '#666666', (0, 0, 1600, 920))
        water.draw(self.screen)
        while state:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    terminate()
                if event.type == pygame.MOUSEBUTTONDOWN:  # при клике левой кнопке мыши стрельба
                    if event.button == 1:
                        x, y = event.pos
                        if self.next_button.update((x, y)):
                            state = False
                        if max > y > self.light.rect.y and 1550 > x > 50:
                            x_before, y_before = self.light.rect.x, self.light.rect.y
                            pygame.draw.rect(self.screen, '#666666', (0, 0, 1600, 920))
                            water.draw(self.screen)
                            self.light.run(event.pos)
                            self.light.rect.x, self.light.rect.y = x_before, y_before

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.light.move_x(-1)
            if keys[pygame.K_RIGHT]:
                self.light.move_x()
            if keys[pygame.K_UP]:
                self.light.move_y(-1, max - 10)
            if keys[pygame.K_DOWN]:
                self.light.move_y(1, max - 10)

            if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT] or keys[pygame.K_UP] or keys[pygame.K_DOWN]:
                pygame.draw.rect(self.screen, '#666666', (0, 0, 1600, 920))
                water.draw(self.screen)

            all_sprites.draw(self.screen)
            self.next()

            pygame.display.flip()
            self.delta = self.clock.tick(FPS)

        # переход к новому уровню
        if self.level != 5:
            self.show_text('Переход на другую локацию', 50)
            self.new_game()
        else:
            self.show_text('Спасибо за внимание!', 50)

    def next(self):
        font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', 30)
        text = font.render('поменять локацию', True, '#FFFFFF')

        self.button_next.draw(self.screen)
        self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 950))

    def show_text(self, text, size):  # вывод текста ('Победа!' или 'Уровень пройден!')
        def draw(text, size):
            self.screen.fill((0, 0, 0))
            font = pygame.font.Font('Data/font/minecraft-ten-font-cyrillic.ttf', size)
            text = font.render(text, True, (255, 0, 0))
            text_x = WIDTH // 2 - text.get_width() // 2
            text_y = HEIGHT // 2 - text.get_height() // 2
            self.screen.blit(text, (text_x, text_y))
            pygame.display.flip()
            time.sleep(1.5)

        draw(text, size)
