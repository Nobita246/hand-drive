import pygame
import random

class Car(pygame.sprite.Sprite):
    def __init__(self, x, y, image=None, color=(255, 0, 0)):
        super().__init__()
        self.width = 100
        self.height = 100
        
        if image:
            self.image = pygame.transform.scale(image, (self.width, self.height))
        else:
            self.image = pygame.Surface((self.width, self.height))
            self.image.fill(color)
            # Add a direction indicator
            pygame.draw.rect(self.image, (255, 255, 255), (5, 5, 40, 20)) # Windshield
        
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed = 0

class PlayerCar(Car):
    def __init__(self, x, y, image=None):
        super().__init__(x, y, image, color=(0, 100, 255))
        self.max_speed = 20
        self.acceleration = 0.5
        self.friction = 0.1
        self.steering_sensitivity = 10
        self.nitro_active = False

    def update(self, state, screen_width):
        # Throttle / Brake Logic
        target_speed = 0
        accel = self.acceleration
        
        if state['nitro']:
            self.nitro_active = True
            accel *= 2
            max_s = self.max_speed * 1.5
            if state['throttle']:
                 self.speed += accel
        else:
            self.nitro_active = False
            max_s = self.max_speed
            if state['throttle']:
                self.speed += accel
            elif state['brake']:
                self.speed -= accel * 2 # Good brakes

        # Friction / Coasting
        if not state['throttle'] and not state['brake']:
            if self.speed > 0:
                self.speed -= self.friction
            elif self.speed < 0:
                self.speed += self.friction
        
        # Clamp Speed
        self.speed = max(0, min(self.speed, max_s)) # No reverse for now

        # Steering
        steer = state['steering'] # -1 to 1
        # Deadzone
        if abs(steer) < 0.1:
            steer = 0
            
        self.rect.x += int(steer * self.steering_sensitivity)

        # Boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width

class BotCar(Car):
    def __init__(self, x, y, lane_speed, image=None):
        r = random.randint(50, 255)
        g = random.randint(50, 255)
        b = random.randint(50, 255)
        super().__init__(x, y, image, color=(r, g, b))
        self.lane_speed = lane_speed # The actual speed of the bot
        self.lane_change_timer = 0
        self.target_x = x

    def update(self, player_speed, track_speed, screen_height):
        # Relative movement
        # If player moves fast (high track_speed), bot moves down (increases Y)
        # relative_speed = player_speed - bot_speed
        # Y change = relative_speed
        
        # We assume 'track_speed' equates to how fast the world moves past.
        # Ideally track_speed == player_speed.
        
        move_speed = track_speed - self.lane_speed
        self.rect.y += move_speed

        # Simple AI: Lane Changing
        # self.lane_change_timer += 1
        # if self.lane_change_timer > 100:
        #     # Logic to change lane... 
        #     pass
        
        # Respawn if off screen (too far down or too far up?)
        # For now, let main.py handle removal/spawning
        pass
