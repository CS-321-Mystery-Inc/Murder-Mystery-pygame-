import pygame

LEVEL_WIDTH = 64
GROUND_ROW = 10
TILE_SIZE = 64

LEVEL_ONE_NPCS = (
    {"id": 101, "name": "Strict Manager", "role": "innocent", "center_x": 1850,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Woah there!", "Who said you could go around interrogating my guests?", "...",
                  "Me? Not at all.", "I'd never do such a thing; I'm just as lost as you.","...",
                  "Well, this whole thing's terrible for business, that's for sure.",
                  "Good luck, I suppose.", "Trouble's always brewing where you least expect it."]},
    {"id": 102, "name": "Nervous Bellhop", "role": "innocent", "center_x": 2660,
     "surface_y": 8 * TILE_SIZE,
     "dialogue": ["Huh?", "You wish to speak with... me?", "...",
                  "Oh dear, you've got the wrong person!", "...",
                  "I mean it! I haven't a clue what happened after the storm.",
                  "I'm just the bellhop, after all.", "Gotta keep things in order."]},
    {"id": 103, "name": "Sneaky Cat", "role": "innocent", "center_x": 1190,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Meow!", "Meow meow meow meow.", "...",
                  "Meow?", "Meow meow meow meow", "..."
                  "MEOW.", "Meow meow meow meow", "...", "...",
                  "*Seems the cat is looking for something important*.", "...",
                  "*You're not sure how you understood that*."]},
)

LEVEL_TWO_NPCS = (
    {"id": 201, "name": "Elder", "role": "culprit", "center_x": 1850,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["Hello, dear. How are you on this fine evening?", "...",
                  "Sorry, young one. What do you mean by that?", "...",
                  "Oh, I'm sure you'll find the culprit soon enough.",
                  "In the meantime, I'll be working on my crafts."]},
    {"id": 202, "name": "Magic User", "role": "innocent", "center_x": 2660,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["With time, the culprit shall be brought to justice.",
                  "If not, certain doom awaits us all...", "...",
                  "(Now where did I place those cards...)"]},
    {"id": 203, "name": "Musician", "role": "innocent", "center_x": 1190,
     "surface_y": GROUND_ROW * TILE_SIZE,
     "dialogue": ["So you're the detective everyone's been talking about?", "...",
                  "Ah, I see.", "I'm afraid I don't have the answers you're looking for, but...",
                  "...I hope my music cheers you up!"]},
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
