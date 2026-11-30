# C
import pygame

C_RED = (150, 27, 27)
C_WHITE = (255, 255, 255)
C_BLACK = (0, 0, 0)
C_YELLOW = (255, 255, 0)
C_GREEN = (0, 128, 0)
C_CYAN = (0, 128, 128)


# E
ENTITY_DAMAGE = {
    'Level1Bg0': 0,
    'Level1Bg1': 0,
    'Level1Bg2': 0,
    'Level1Bg3': 0,
    'Level2Bg0': 0,
    'Level2Bg1': 0,
    'Level2Bg2': 0,
    'Level2Bg3': 0,
    'Level2Bg4': 0,
    'Level2Bg5': 0,
    'Player1': 1,
    'Player1Shot': 25,
    'Enemy1': 1,
    'Enemy1Shot': 20,
    'Enemy2': 1,
    'Enemy2Shot': 15,
}

ENTITY_SCORE = {
    'Level1Bg0': 0,
    'Level1Bg1': 0,
    'Level1Bg2': 0,
    'Level1Bg3': 0,
    'Level2Bg0': 0,
    'Level2Bg1': 0,
    'Level2Bg2': 0,
    'Level2Bg3': 0,
    'Level2Bg4': 0,
    'Level2Bg5': 0,
    'Player1': 0,
    'Player1Shot': 0,
    'Enemy1': 100,
    'Enemy1Shot': 0,
    'Enemy2': 125,
    'Enemy2Shot': 0,
}

ENTITY_HEALTH = {
    'Level1Bg0': 999,
    'Level1Bg1': 999,
    'Level1Bg2': 999,
    'Level1Bg3': 999,
    'Level2Bg0': 999,
    'Level2Bg1': 999,
    'Level2Bg2': 999,
    'Level2Bg3': 999,
    'Level2Bg4': 999,
    'Level2Bg5': 999,
    'Player1': 200,
    'Player1Shot': 1,
    'Enemy1': 50,
    'Enemy1Shot' : 1,
    'Enemy2': 60,
    'Enemy2Shot' : 1,
}
EVENT_ENEMY = pygame.USEREVENT + 1
EVENT_TIMEOUT = pygame.USEREVENT + 2
ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 0.5,
    'Level1Bg2': 0.7,
    'Level1Bg3': 2,
    'Level2Bg0': 0,
    'Level2Bg1': 0.5,
    'Level2Bg2': 0.7,
    'Level2Bg3': 2,
    'Level2Bg4': 1,
    'Level2Bg5': 1.5,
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
SPAWN_TIME = 3000

# T
TIMEOUT_STEP = 100 #100ms
TIMEOUT_LEVEL = 30000 #20s

# W
WIN_WIDTH = 576
WIN_HEIGHT = 324