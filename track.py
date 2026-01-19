import pygame
import random
from car import BotCar

class Track:
    def __init__(self, screen_width, screen_height, bot_image=None):
        self.w = screen_width
        self.h = screen_height
        self.bot_image = bot_image
        self.road_width = 800
        self.road_x = (self.w - self.road_width) // 2
        self.lane_marker_h = 50
        self.gap_h = 50
        self.scroll_y = 0
        
        self.bots = pygame.sprite.Group()
        self.spawn_timer = 0
        
        # Track Colors
        self.c_grass = (34, 139, 34)
        self.c_road = (50, 50, 50)
        self.c_marker = (255, 255, 255)
        self.c_border = (200, 0, 0)

    def update(self, player_speed):
        # Update Scroll for visual effect
        self.scroll_y += player_speed
        if self.scroll_y >= (self.lane_marker_h + self.gap_h):
            self.scroll_y = 0
            
        # Update Bots (Movement relative to player)
        # Bots move at their own speed. 
        # Screen Y change = player_speed - bot_speed.
        for bot in self.bots:
            bot.update(player_speed, player_speed, self.h)
            
            # Remove if off screen
            if bot.rect.top > self.h:
                bot.kill() # Behind player
            elif bot.rect.bottom < -200:
                bot.kill() # Too far ahead (if player stops and bot keeps going)

        # Spawing
        self.spawn_timer += 1
        if self.spawn_timer > 60: # Every 60 frames approx (1 sec)
            if random.random() < 0.05: # Chance to spawn
                self.spawn_bot(player_speed)
                self.spawn_timer = 0

    def spawn_bot(self, player_speed):
        # Determine lane
        lanes = [
            self.road_x + (self.road_width // 4) - 25,
            self.road_x + (self.road_width // 2) - 25,
            self.road_x + (3 * self.road_width // 4) - 25
        ]
        
        x = random.choice(lanes)
        y = -150 # Start above screen
        
        # Bot speed shouldn't be faster than player max usually, or they zoom past
        # Let's say bots go 10-15 speed. Player goes 0-20.
        speed = random.randint(5, 15) 
        
        bot = BotCar(x, y, speed, self.bot_image)
        self.bots.add(bot)

    def check_collision(self, player_rect):
        # Road Boundaries
        if player_rect.left < self.road_x or player_rect.right > (self.road_x + self.road_width):
            return True
            
        # Bots
        for bot in self.bots:
            # Simple rect collision. For more precision, we'd use masks.
            # Reduce bot rect slightly for simpler gameplay
            hitbox = bot.rect.inflate(-10, -10)
            if player_rect.colliderect(hitbox):
                return True
        return False

    def draw(self, surface):
        # Draw Grass
        surface.fill(self.c_grass)
        
        # Draw Road
        pygame.draw.rect(surface, self.c_road, (self.road_x, 0, self.road_width, self.h))
        
        # Draw Borders
        border_w = 10
        pygame.draw.rect(surface, self.c_border, (self.road_x, 0, border_w, self.h))
        pygame.draw.rect(surface, self.c_border, (self.road_x + self.road_width - border_w, 0, border_w, self.h))
        
        # Draw Lane Markers
        # 3 lanes -> 2 lines
        center = self.road_x + self.road_width // 2
        left_lane = self.road_x + self.road_width // 4
        right_lane = self.road_x + 3 * self.road_width // 4
        
        lines_x = [left_lane, center, right_lane] # Actually we have 4 lanes roughly if 800px wide. 
        # Let's stick to 3 lanes? 800/3 ~ 266px per lane.
        # Lines at 1/3 and 2/3.
        lane_x_1 = self.road_x + self.road_width // 3
        lane_x_2 = self.road_x + 2 * self.road_width // 3
        
        marker_y = -self.lane_marker_h + self.scroll_y
        while marker_y < self.h:
            pygame.draw.rect(surface, self.c_marker, (lane_x_1 - 5, marker_y, 10, self.lane_marker_h))
            pygame.draw.rect(surface, self.c_marker, (lane_x_2 - 5, marker_y, 10, self.lane_marker_h))
            marker_y += (self.lane_marker_h + self.gap_h)
            
        # Draw Bots
        self.bots.draw(surface)
