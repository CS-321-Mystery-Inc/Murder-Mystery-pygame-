import pygame

LEVEL_WIDTH = 64
GROUND_ROW = 10
TILE_SIZE = 64

LEVEL_ONE_NPCS = (
    {"id": 101, "name": "Strict Manager", "role": "innocent", "center_x": 1850,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Line 1"]},
    {"id": 102, "name": "Nervous Bellhop", "role": "innocent", "center_x": 2660,
     "surface_y": 8 * TILE_SIZE,
     "dialogue": ["Line 1", "Line 2"]},
    {"id": 103, "name": "Sneaky Cat", "role": "innocent", "center_x": 1190,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Line 1"]},
)

LEVEL_TWO_NPCS = (
    {"id": 201, "name": "Elder", "role": "culprit", "center_x": 1850,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Line 1"]},
    {"id": 202, "name": "Magician", "role": "innocent", "center_x": 2660,
     "surface_y": 8 * TILE_SIZE,
     "dialogue": ["Line 1", "Line 2"]},
    {"id": 203, "name": "Storm Chaser", "role": "innocent", "center_x": 1190,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Line 1"]},
)

class NPC(pygame.sprite.Sprite):
    def __init__(self, pos, image, name, role, status="idle", dialogue=[]):
        super().__init__()
        self.pos = list(pos)
        self.image = image
        self.name = name
        self.role = role
        self.status = status
        self.dialogue = dialogue
        self.rect = self.image.get_rect(topleft=pos)

    def can_start_convo(self, player):
        return self.rect.colliderect(player.get_rect())
