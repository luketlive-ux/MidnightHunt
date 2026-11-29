# C
import pygame

COLOR_RED = (150, 27, 27)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_YELLOW = (255, 255, 0)


# E
ENTITY_HEALTH = {
    'Level1Bg0': 999,
    'Level1Bg1': 999,
    'Level1Bg2': 999,
    'Level1Bg3': 999,
    'Player1': 200,
    'Player1Shot': 1,
    'Enemy1': 50,
    'Enemy1Shot' : 1,
    'Enemy2': 60,
    'Enemy2Shot' : 1,
}
EVENT_ENEMY = pygame.USEREVENT + 1

ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 0.5,
    'Level1Bg2': 0.7,
    'Level1Bg3': 2,
    'Player1': 3,
    'Player1Shot': 3,
    'Enemy1': 2,
    'Enemy1Shot': 6,
    'Enemy2': 1,
    'Enemy2Shot': 3,
}
ENTITY_SHOT_DELAY = {
    'Player1': 20,
    'Enemy1': 80,
    'Enemy2': 150,
}

# M
MENU_OPTION = ('NEW GAME',
               'SCORE',
               'EXIT')

# P
PLAYER_KEY_UP = {'Player1': pygame.K_UP}
PLAYER_KEY_DOWN = {'Player1': pygame.K_DOWN}
PLAYER_KEY_LEFT = {'Player1': pygame.K_LEFT}
PLAYER_KEY_RIGHT = {'Player1': pygame.K_RIGHT}
PLAYER_KEY_SHOOT = {'Player1': pygame.K_RCTRL}

# S
SPAWN_TIME = 4000

# W
WIN_WIDTH = 576
WIN_HEIGHT = 324