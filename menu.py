import pygame

class Menu:
    def __init__(self, game):
        self.game = game
        self.mid_w, self.mid_h = game.DISPLAY_W // 2, game.DISPLAY_H // 2
        self.run_display = True
        self.cursor_rect = pygame.Rect(0, 0, 20, 20)
        self.offset = -100

    def draw_cursor(self):
        self.game.draw_text("*", 15, self.cursor_rect.x, self.cursor_rect.y)

    def blit_screen(self):
        self.game.window.blit(self.game.display, (0, 0))
        pygame.display.update()
        self.game.reset_keys()

class MainMenu(Menu):
    def __init__(self, game):
        Menu.__init__(self, game)
        self.state = "start"
        self.startx, self.starty = self.mid_w, self.mid_h + 30
        self.optionsx, self.optionsy = self.mid_w, self.mid_h + 50
        self.creditsx, self.credisy = self.mid_w, self.mid_h + 70
        self.cursor_rect.midtop = (self.startx + self.offset, self.starty)
        self.game.x,self.game.y = 0,0
        self.bg_speed_x = 0.65
        self.bg_speed_y = 0.65

    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            self.check_input()
            self.draw_bg()
            self.game.draw_text("Main Menu", 42, self.game.DISPLAY_W // 2, self.game.DISPLAY_H // 2 - 20)
            self.game.draw_text("Start Game", 20, self.startx, self.starty)
            self.game.draw_text("Options", 20, self.optionsx, self.optionsy)
            self.game.draw_text("Credits", 20, self.creditsx, self.credisy)
            self.draw_cursor()
            self.blit_screen()

    def draw_bg(self):
        bg = self.game.menu_BG
        bg_w, bg_h = bg.get_width(), bg.get_height()

        self.game.x = (self.game.x + self.bg_speed_x) % bg_w
        self.game.y = (self.game.y + self.bg_speed_y) % bg_h

        cols = self.game.DISPLAY_W // bg_w + 2
        rows = self.game.DISPLAY_H // bg_h + 2

        for i in range(-1, cols):
            for j in range(-1, rows):
                self.game.display.blit(
                    bg,
                    (i * bg_w - self.game.x, j * bg_h - self.game.y)
                )

    def move_cursor(self):
        if self.game.DOWN_KEY:
            if self.state == "start":
                self.cursor_rect.midtop = (self.optionsx + self.offset, self.optionsy)
                self.state = "options"
            elif self.state == "options":
                self.cursor_rect.midtop = (self.creditsx + self.offset, self.credisy)
                self.state = "credits"
            elif self.state == "credits":
                self.cursor_rect.midtop = (self.startx + self.offset, self.starty)
                self.state = "start"
        elif self.game.UP_KEY:
            if self.state == "start":
                self.cursor_rect.midtop = (self.creditsx + self.offset, self.credisy)
                self.state = "credits"
            elif self.state == "options":
                self.cursor_rect.midtop = (self.startx + self.offset, self.starty)
                self.state = "start"
            elif self.state == "credits":
                self.cursor_rect.midtop = (self.optionsx + self.offset, self.optionsy)
                self.state = "options"

    def check_input(self):
        self.move_cursor()
        if self.game.START_KEY:
            if self.state == "start":
                self.game.playing = True
            elif self.state == "options":
                self.game.curr_menu = self.game.options
            elif self.state == "credits":
                self.game.curr_menu = self.game.credits
            self.run_display = False

class OptionsMenu(Menu):
    def __init__(self, game):
        Menu.__init__(self, game)
        self.state = "volume"
        self.volx, self.voly = self.mid_w, self.mid_h + 20
        self.controlsx, self.controlsy = self.mid_w, self.mid_h + 40
        self.cursor_rect.midtop = (self.volx + self.offset, self.voly)
        self.game.x, self.game.y = 0, 0
        self.bg_speed_x = 0.65
        self.bg_speed_y = 0.65

    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            self.check_input()
            self.draw_bg()
            self.game.draw_text("Options", 24, self.game.DISPLAY_W // 2, self.game.DISPLAY_H // 2 - 30)
            self.game.draw_text("Volume", 20, self.volx, self.voly)
            self.game.draw_text("Controls", 20, self.controlsx, self.controlsy)
            self.draw_cursor()
            self.blit_screen()

    def check_input(self):
        if self.game.BACK_KEY:
            self.game.curr_menu = self.game.main_menu
            self.run_display = False

        elif self.game.UP_KEY or self.game.DOWN_KEY:
            if self.state == "volume":
                self.state = "controls"
                self.cursor_rect.midtop = (self.controlsx + self.offset, self.controlsy)
            elif self.state == "controls":
                self.state = "volume"
                self.cursor_rect.midtop = (self.volx + self.offset, self.voly)

        elif self.game.START_KEY:
            pass

    def draw_bg(self):
        bg = self.game.menu_BG
        bg_w, bg_h = bg.get_width(), bg.get_height()

        self.game.x = (self.game.x + self.bg_speed_x) % bg_w
        self.game.y = (self.game.y + self.bg_speed_y) % bg_h

        cols = self.game.DISPLAY_W // bg_w + 2
        rows = self.game.DISPLAY_H // bg_h + 2

        for i in range(-1, cols):
            for j in range(-1, rows):
                self.game.display.blit(
                    bg,
                    (i * bg_w - self.game.x, j * bg_h - self.game.y)
                )

class CreditsMenu(Menu):
    def __init__(self, game):
        Menu.__init__(self, game)
        self.game.x, self.game.y = 0, 0
        self.bg_speed_x = 0.65
        self.bg_speed_y = 0.65

    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            if self.game.START_KEY or self.game.BACK_KEY:
                self.game.curr_menu = self.game.main_menu
                self.run_display = False
            self.draw_bg()
            self.game.draw_text("Credits", 24, self.game.DISPLAY_W // 2, self.game.DISPLAY_H // 2 - 20)
            self.game.draw_text("Made by Woddson", 18, self.game.DISPLAY_W // 2, self.game.DISPLAY_H // 2 + 10)
            self.blit_screen()

    def draw_bg(self):
        bg = self.game.menu_BG
        bg_w, bg_h = bg.get_width(), bg.get_height()

        self.game.x = (self.game.x + self.bg_speed_x) % bg_w
        self.game.y = (self.game.y + self.bg_speed_y) % bg_h

        cols = self.game.DISPLAY_W // bg_w + 2
        rows = self.game.DISPLAY_H // bg_h + 2

        for i in range(-1, cols):
            for j in range(-1, rows):
                self.game.display.blit(
                    bg,
                    (i * bg_w - self.game.x, j * bg_h - self.game.y)
                )







