import pygame
import cv2
import numpy as np

class UI:
    def __init__(self, screen_width, screen_height):
        self.w = screen_width
        self.h = screen_height
        self.font_large = pygame.font.SysFont("Arial", 60, bold=True)
        self.font_med = pygame.font.SysFont("Arial", 40, bold=True)
        self.font_small = pygame.font.SysFont("Arial", 20)
        
        # Colors
        self.c_white = (255, 255, 255)
        self.c_red = (255, 0, 0)
        self.c_green = (0, 255, 0)
        self.c_black = (0, 0, 0)
        self.c_panel = (0, 0, 0, 150) # Semi-transparent

    def draw_menu(self, surface):
        surface.fill((20, 20, 40))
        
        title = self.font_large.render("HAND DRIVE", True, (0, 255, 255))
        start_txt = self.font_med.render("Press 'S' or Open Hand to Start", True, self.c_white)
        quit_txt = self.font_med.render("Press 'Q' to Quit", True, self.c_white)
        
        surface.blit(title, (self.w//2 - title.get_width()//2, 100))
        surface.blit(start_txt, (self.w//2 - start_txt.get_width()//2, 300))
        surface.blit(quit_txt, (self.w//2 - quit_txt.get_width()//2, 400))

    def draw_hud(self, surface, car, state, distance):
        # Speedometer
        speed_txt = self.font_large.render(f"{int(car.speed * 5)} km/h", True, (0, 255, 255))
        surface.blit(speed_txt, (20, 20))
        
        # Distance/Score
        dist_txt = self.font_med.render(f"Dist: {int(distance)}m", True, self.c_white)
        surface.blit(dist_txt, (self.w//2 - dist_txt.get_width()//2, 20))
        
        # Gesture Status
        status_txt = "IDLE"
        color = self.c_white
        if state['nitro']: 
            status_txt = "NITRO"
            color = (0, 0, 255) # Blue
        elif state['brake']: 
            status_txt = "BRAKING"
            color = self.c_red
        elif state['throttle']: 
            status_txt = "GAS"
            color = self.c_green
            
        g_txt = self.font_med.render(status_txt, True, color)
        surface.blit(g_txt, (20, self.h - 60))
        
        # Steering Bar
        bar_w = 200
        bar_h = 20
        pygame.draw.rect(surface, (100, 100, 100), (self.w//2 - bar_w//2, self.h - 40, bar_w, bar_h))
        # Marker
        marker_x = (self.w//2) + (state['steering'] * (bar_w//2))
        pygame.draw.rect(surface, (255, 255, 0), (marker_x - 5, self.h - 45, 10, 30))

    def draw_webcam(self, surface, frame):
        if frame is None:
            return
            
        # Resize to small thumbnail
        thumb_w, thumb_h = 320, 240
        
        # Convert CV2 (BGR) to Pygame (RGB)
        # CV2 image is (row, col, colors) -> (height, width, 3)
        # Pygame surface expects (width, height)
        # So we need to rotate properly
        frame = cv2.resize(frame, (thumb_w, thumb_h))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Pygame uses (width, height) indexing for pixels, but image buffer is rows(height).
        # We need to swap axes so it displays correctly.
        frame = np.swapaxes(frame, 0, 1)
        
        pygame_surf = pygame.surfarray.make_surface(frame)
        
        # Draw in bottom right
        surface.blit(pygame_surf, (self.w - thumb_w - 20, self.h - thumb_h - 20))
        pygame.draw.rect(surface, (0, 255, 255), (self.w - thumb_w - 20, self.h - thumb_h - 20, thumb_w, thumb_h), 2)

    def draw_game_over(self, surface, score):
        s = pygame.Surface((self.w, self.h)) # Overlay
        s.set_alpha(200)
        s.fill((0,0,0))
        surface.blit(s, (0,0))
        
        txt = self.font_large.render("CRASHED!", True, self.c_red)
        score_txt = self.font_med.render(f"Final Distance: {int(score)}m", True, self.c_white)
        instr = self.font_small.render("Press 'R' or Open Hand to Restart", True, self.c_white)
        
        surface.blit(txt, (self.w//2 - txt.get_width()//2, 200))
        surface.blit(score_txt, (self.w//2 - score_txt.get_width()//2, 300))
        surface.blit(instr, (self.w//2 - instr.get_width()//2, 400))
