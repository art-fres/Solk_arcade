import enum
import arcade
from const import SCREEN_WIDTH, SCREEN_HEIGHT



class FaceDirection(enum.Enum):
    LEFT = 0
    RIGHT = 1


class Hero(arcade.Sprite):
    def __init__(self):
        super().__init__()

        self.scale = 4
        self.speed = 300

        # Загрузка текстур
        self.idle_texture = arcade.load_texture("assets/player/idle_right_0.png")
        self.texture = self.idle_texture
        self.walk_textures = []
        for i in range(0, 4):
            texture = arcade.load_texture(f"assets/player/walk_right_{i}.png")
            self.walk_textures.append(texture)


        self.idle_texture_left = self.idle_texture.flip_horizontally()
        self.walk_textures_left = [t.flip_horizontally()
                                   for t in self.walk_textures]

        self.current_texture = 0
        self.texture_change_time = 0
        self.texture_change_delay = 0.1

        self.is_walking = False
        self.face_direction = FaceDirection.RIGHT

        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2

    def update_animation(self, delta_time: float = 1 / 60):
        if self.is_walking:
            self.texture_change_time += delta_time
            if self.texture_change_time >= self.texture_change_delay:
                self.texture_change_time = 0
                self.current_texture += 1
                if self.current_texture >= len(self.walk_textures):
                    self.current_texture = 0
                if self.face_direction == FaceDirection.RIGHT:
                    self.texture = self.walk_textures[self.current_texture]
                else:
                    self.texture = self.walk_textures_left[self.current_texture]
        else:
            if self.face_direction == FaceDirection.RIGHT:
                self.texture = self.idle_texture
            else:
                self.texture = self.idle_texture_left

    def update(self, delta_time, keys_pressed):
        dx, dy = 0, 0
        if arcade.key.LEFT in keys_pressed or arcade.key.A in keys_pressed:
            dx -= self.speed * delta_time
        if arcade.key.RIGHT in keys_pressed or arcade.key.D in keys_pressed:
            dx += self.speed * delta_time
        if arcade.key.UP in keys_pressed or arcade.key.W in keys_pressed:
            dy += self.speed * delta_time
        if arcade.key.DOWN in keys_pressed or arcade.key.S in keys_pressed:
            dy -= self.speed * delta_time


        if dx != 0 and dy != 0:
            factor = 0.7071
            dx *= factor
            dy *= factor

        self.center_x += dx
        self.center_y += dy

        if dx < 0:
            self.face_direction = FaceDirection.LEFT
        elif dx > 0:
            self.face_direction = FaceDirection.RIGHT


        self.center_x = max(self.width / 2,
                            min(SCREEN_WIDTH - self.width / 2, self.center_x))
        self.center_y = max(self.height / 2,
                            min(SCREEN_HEIGHT - self.height / 2, self.center_y))

        self.is_walking = bool(dx or dy)
