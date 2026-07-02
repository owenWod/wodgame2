import pygame.mouse

from menu import *


WIDTH = 1280
HEIGHT = 720
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.running, self.playing = True, False
        self.UP_KEY, self.DOWN_KEY, self.START_KEY, self.BACK_KEY = False, False, False, False
        self.DISPLAY_W, self.DISPLAY_H = WIDTH, HEIGHT
        self.display = pygame.Surface((self.DISPLAY_W, self.DISPLAY_H))
        self.window = pygame.display.set_mode((WIDTH, HEIGHT))
        self.font_name = 'Bungee-Regular.ttf'
        self.BLACK, self.DARKBLUE, self.WHITE = (0, 0, 0), (0, 21, 127), (255, 255, 255)
        self.clock = pygame.time.Clock()

        self.menu_BG = pygame.image.load("MainMenuBG.jpg").convert()
        self.main_menu = MainMenu(self)
        self.options = OptionsMenu(self)
        self.credits = CreditsMenu(self)
        self.curr_menu = self.main_menu

        self.crosshair = Crosshair("xhair.png")
        self.crosshair_group = pygame.sprite.Group()
        self.crosshair_group.add(self.crosshair)

        self.sprites = []
        self.sprites.append(pygame.image.load("PIST2-1.png.png").convert_alpha())
        self.sprites.append(pygame.image.load("PIST2-2.png.png").convert_alpha())
        self.sprites.append(pygame.image.load("PIST2-3.png.png").convert_alpha())
        self.sprites.append(pygame.image.load("PIST2-4.png.png").convert_alpha())
        self.sprites.append(pygame.image.load("PIST2-5.png.png").convert_alpha())
        self.current_sprite = 0
        self.image_gun = self.sprites[self.current_sprite]

        self.rect = self.image_gun.get_rect()

        self.image_hole = pygame.image.load("hole.png").convert_alpha()
        self.image_hole = pygame.transform.smoothscale_by(self.image_hole, 0.4)

        self.is_animating = False

        self.bullet_holes = []
        self.reload_req = False

    def animate(self):
        self.is_animating = True

    def update_gun(self, speed):
        if self.is_animating:
            self.current_sprite += speed

        if self.current_sprite >= len(self.sprites):
            self.current_sprite = 0
            self.is_animating = False

        self.image_gun = self.sprites[int(self.current_sprite)]
        self.image_gun = pygame.transform.scale2x(self.image_gun)

        self.display.blit(self.image_gun, (625, 215))

    def game_loop(self):
        while self.playing:
            self.check_events()
            self.reload_screen()
            self.crosshair.rect.center = pygame.mouse.get_pos()

            if self.BACK_KEY:
                self.playing = False

            self.display.blit(self.menu_BG, (0,0))

            for pos in self.bullet_holes:
                hole_x = pos[0] - (self.image_hole.get_width() // 2)
                hol_y = pos[1] - (self.image_hole.get_height() // 2)
                self.display.blit(self.image_hole, (hole_x, hol_y))

            self.update_gun(0.5)
            self.crosshair_group.draw(self.display)

            self.window.blit(self.display, (0,0))
            pygame.display.update()

            self.reset_keys()

    def check_events(self):
        self.clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running, self.playing = False, False
                self.curr_menu.run_display = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.START_KEY = True
                if event.key == pygame.K_BACKSPACE:
                    self.BACK_KEY = True
                if event.key == pygame.K_s:
                    self.DOWN_KEY = True
                if event.key == pygame.K_w:
                    self.UP_KEY = True
                if event.key == pygame.K_r:
                    self.reload_req = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.animate()
                    self.bullet_holes.append(pygame.mouse.get_pos())
                    self.sound_manager("gunshot.mp3")

    def reset_keys(self):
        self.BACK_KEY, self.UP_KEY, self.DOWN_KEY, self.START_KEY = False, False, False, False

    def sound_manager(self, sound):
        pygame.mixer.music.load(sound)
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play()

    def reload_screen(self):
        if self.reload_req:
            self.bullet_holes.clear()
            self.sound_manager("reload.mp3")
            self.reload_req = False

    def draw_text(self, text, size, x, y):
        font = pygame.font.Font(self.font_name, size)
        text_surface = font.render(text, True, self.WHITE)
        text_rect = text_surface.get_rect()
        text_rect.center = (x, y)
        self.display.blit(text_surface, text_rect)

class Crosshair(pygame.sprite.Sprite):
    def __init__(self, image_path):
        super().__init__()
        raw_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.smoothscale(raw_image, (48, 48))
        self.rect = self.image.get_rect()










