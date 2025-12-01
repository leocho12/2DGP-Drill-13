from pico2d import *
import game_world
import game_framework
import random
import court
import common

class Ball:
    image = None

    def __init__(self, x = None, y = None):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x if x else random.randint(100, common.court.w - 100)
        self.y = y if y else random.randint(100, common.court.h - 100)

    def draw(self):
        sx = self.x - common.court.window_left  # 화면상의 x위치
        sy = self.y - common.court.window_bottom  # 화면상의 y위치
        self.image.draw(sx, sy)
        #draw_rectangle(*self.get_bb())

    def update(self):
        self.x = clamp(50.0, self.x, float(common.court.w - 50))
        self.y = clamp(50.0, self.y, float(common.court.h - 50))

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        match group:
            case 'boy:ball':
                game_world.remove_object(self)
