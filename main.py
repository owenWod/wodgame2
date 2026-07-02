from game import Game
import pygame

g = Game()

while g.running:
    pygame.mouse.set_visible(False)
    g.curr_menu.display_menu()
    g.game_loop()
