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
        
        self.scroll_y = 0
        self.bots = pygame.sprite.Group()
        self.spawn_timer = 0
        
        # Load Asphalt Texture
        try:
            self.texture = pygame.image.load("assets/images/road_texture.png").convert()
            # Tile it if needed or just stretch. Let's tile vertically.
            # Assuming texture is roughly square.
        except:
            self.texture = None

        # Colors
        self.c_grass = (30, 30, 30) # Dark styling (off-track)
        self.c_road = (40, 40, 40)
        self.c_marker = (200, 200, 200)
        self.c_rumble_red = (200, 0, 0)
        self.c_rumble_white = (200, 200, 200)

    def update(self, player_speed):
        self.scroll_y += player_speed
        
        # Bots
        for bot in self.bots:
            bot.update(player_speed, player_speed, self.h)
            if bot.rect.top > self.h:
                bot.kill()
            elif bot.rect.bottom < -200:
                bot.kill()

        # Spawning Logic (Smarter)
        self.spawn_timer += 1
        # Difficulty scales with speed? simplified for now.
        if self.spawn_timer > 60:
            if random.random() < 0.05:
                self.spawn_bot(player_speed)
                self.spawn_timer = 0
                
    def spawn_bot(self, player_speed):
        lanes = [
            self.road_x + (self.road_width // 6),
            self.road_x + (self.road_width // 2),
            self.road_x + (5 * self.road_width // 6)
        ]
        # Random offset - Removed fixed offset to center properly
        x = random.choice(lanes)
        y = -200
        speed = random.randint(5, 15) 
        
        bot = BotCar(x, y, speed, self.bot_image)
        self.bots.add(bot)

    def check_collision(self, player_rect):
        # Road Boundaries (slightly forgiving)
        if player_rect.left < self.road_x + 10 or player_rect.right > (self.road_x + self.road_width - 10):
            return True
            
        # Bot Collision
        # Use a smaller hitbox for fairness (adjusted for 100px width)
        p_hitbox = player_rect.inflate(-40, -20)
        for bot in self.bots:
            b_hitbox = bot.rect.inflate(-40, -20)
            if p_hitbox.colliderect(b_hitbox):
                return True
        return False

    def draw(self, surface):
        # Background (Grass/Off-road)
        surface.fill(self.c_grass)
        
        # Draw Road Texture
        if self.texture:
            # We need to tile the texture over the road area
            # Calculate scroll offset for texture
            rel_y = self.scroll_y % self.texture.get_height()
            
            # Tile logic for road strip
            # Draw top part
            tile_h = self.texture.get_height()
            
            # Simple approach: Draw a big vertical strip of repeated textures
            # Optimization: Blit only visible tiles.
            
            # Draw from -tile_h + rel_y down to screen_h
            y = -tile_h + rel_y
            while y < self.h:
                # Center the texture horizontally or tile it? 
                # Assuming texture width >= road width. If not, stretch or tile.
                # Let's just stretch for ease if mostly seamless.
                scaled_tex = pygame.transform.scale(self.texture, (self.road_width, tile_h))
                surface.blit(scaled_tex, (self.road_x, y))
                y += tile_h
        else:
            pygame.draw.rect(surface, self.c_road, (self.road_x, 0, self.road_width, self.h))
        
        # Draw Rumble Strips
        rumble_w = 20
        rumble_h = 40
        
        r_y = -rumble_h + (self.scroll_y % (rumble_h * 2))
        while r_y < self.h:
            # Left Side
            color = self.c_rumble_red if (int((self.scroll_y + r_y) / rumble_h) % 2) == 0 else self.c_rumble_white
            pygame.draw.rect(surface, color, (self.road_x - rumble_w, r_y, rumble_w, rumble_h))
            # Right Side
            pygame.draw.rect(surface, color, (self.road_x + self.road_width, r_y, rumble_w, rumble_h))
            r_y += rumble_h

        # Lane Markers (Dashed)
        # 3 lanes = 2 dividers
        marker_h = 80
        gap_h = 80
        total_seg = marker_h + gap_h
        
        lane_x_1 = self.road_x + self.road_width // 3
        lane_x_2 = self.road_x + 2 * self.road_width // 3
        
        m_y = -marker_h + (self.scroll_y % total_seg)
        while m_y < self.h:
            pygame.draw.rect(surface, self.c_marker, (lane_x_1 - 2, m_y, 4, marker_h))
            pygame.draw.rect(surface, self.c_marker, (lane_x_2 - 2, m_y, 4, marker_h))
            m_y += total_seg
            
        # Draw Bots
        self.bots.draw(surface)
