import pygame
import cv2
import numpy as np

class UI:
    def __init__(self, screen_width, screen_height):
        self.w = screen_width
        self.h = screen_height
        
        # Fonts
        # Attempt to use a system font that looks technical
        self.font_digital_lg = pygame.font.match_font('consolas, monaco, monospace')
        self.font_digital_lg = pygame.font.Font(self.font_digital_lg, 60) if self.font_digital_lg else pygame.font.SysFont("Arial", 60, bold=True)
        
        self.font_std_med = pygame.font.SysFont("Arial", 24, bold=False)
        self.font_std_small = pygame.font.SysFont("Arial", 16)
        
        # Colors (Professional Palette)
        self.c_bg_dark = (20, 20, 25)
        self.c_accent_primary = (0, 150, 255) # Electric Blue
        self.c_accent_secondary = (0, 255, 200) # Neon Cyan
        self.c_text_white = (230, 230, 230)
        self.c_text_gray = (150, 150, 150)
        self.c_danger = (255, 69, 0) # Red-Orange
        self.c_panel_bg = (10, 10, 15, 200) # Dark semi-transparent
        
        # Cache surfaces
        self.overlay_surface = pygame.Surface((self.w, self.h), pygame.SRCALPHA)

    def draw_panel(self, surface, rect, border=True):
        # Glassmorphism effect
        s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        s.fill(self.c_panel_bg)
        surface.blit(s, (rect[0], rect[1]))
        
        if border:
            pygame.draw.rect(surface, (255, 255, 255, 50), rect, 1, border_radius=5)

    def draw_menu(self, surface):
        # Dark blurred BG effect simulated with fill for performance
        surface.fill(self.c_bg_dark)
        
        # Center Box
        box_w, box_h = 400, 500
        box_x = (self.w - box_w) // 2
        box_y = (self.h - box_h) // 2
        
        self.draw_panel(surface, (box_x, box_y, box_w, box_h))
        
        # Title
        title = self.font_digital_lg.render("HAND DRIVE", True, self.c_accent_primary)
        surface.blit(title, (self.w//2 - title.get_width()//2, box_y + 40))
        
        # Subtitle
        sub = self.font_std_med.render("PRECISION RACING SIMULATOR", True, self.c_text_gray)
        surface.blit(sub, (self.w//2 - sub.get_width()//2, box_y + 100))
        
        # Options
        opts = ["START RACE (Open Hand)", "CALIBRATE", "EXIT (Fist)"]
        y_off = 200
        for opt in opts:
            txt = self.font_std_med.render(opt, True, self.c_text_white)
            surface.blit(txt, (self.w//2 - txt.get_width()//2, box_y + y_off))
            y_off += 60

    def draw_hud(self, surface, car, state, distance):
        # 1. Top Left: Speedometer
        panel_w = 220
        panel_h = 100
        self.draw_panel(surface, (20, 20, panel_w, panel_h))
        
        speed_val = int(car.speed * 10) # Scale up for "km/h" feel
        spd_color = self.c_text_white if speed_val < 150 else self.c_accent_secondary
        
        spd_txt = self.font_digital_lg.render(f"{speed_val}", True, spd_color)
        lbl_txt = self.font_std_small.render("KM/H", True, self.c_text_gray)
        
        surface.blit(spd_txt, (40, 30))
        surface.blit(lbl_txt, (40 + spd_txt.get_width() + 10, 65))
        
        # 2. Top Center: Lap/Dist
        c_panel_w = 300
        self.draw_panel(surface, (self.w//2 - c_panel_w//2, 20, c_panel_w, 60))
        dist_txt = self.font_std_med.render(f"DISTANCE: {int(distance)}m", True, self.c_text_white)
        surface.blit(dist_txt, (self.w//2 - dist_txt.get_width()//2, 35))
        
        # 3. Top Right: Nitro
        n_panel_w = 200
        self.draw_panel(surface, (self.w - n_panel_w - 20, 20, n_panel_w, 60))
        
        # Bar
        bar_w = 160
        bar_h = 10
        pygame.draw.rect(surface, (50, 50, 50), (self.w - n_panel_w + 20, 45, bar_w, bar_h))
        if state['nitro']:
            fill_w = bar_w
            col = self.c_accent_secondary
        else:
            fill_w = bar_w * 0.5 # Dummy value logic could be improved
            col = self.c_accent_primary
        
        pygame.draw.rect(surface, col, (self.w - n_panel_w + 20, 45, fill_w, bar_h))
        lbl_nitro = self.font_std_small.render("NITRO", True, self.c_text_gray)
        surface.blit(lbl_nitro, (self.w - n_panel_w + 20, 25))

        # 4. Bottom Left: Gesture Status (Icons)
        g_panel_w = 250
        g_panel_h = 100
        self.draw_panel(surface, (20, self.h - g_panel_h - 20, g_panel_w, g_panel_h))
        
        status_txt = "NEUTRAL"
        color = self.c_text_gray
        if state['nitro']: 
            status_txt = "BOOSTING"
            color = self.c_accent_secondary
        elif state['brake']: 
            status_txt = "BRAKING"
            color = self.c_danger
        elif state['throttle']: 
            status_txt = "ACCELERATING"
            color = self.c_accent_primary
            
        # Turning
        if state['steering'] < -0.2:
            status_txt = "TURNING LEFT"
        elif state['steering'] > 0.2:
            status_txt = "TURNING RIGHT"
            
        st_lbl = self.font_std_med.render(status_txt, True, color)
        surface.blit(st_lbl, (40, self.h - g_panel_h + 35))
        
    def draw_webcam(self, surface, frame):
        if frame is None: return
        
        thumb_w, thumb_h = 240, 180
        # Resize/Convert
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_rgb = cv2.resize(frame_rgb, (thumb_w, thumb_h))
        frame_rgb = np.flip(frame_rgb, axis=1) # Un-mirror for self-view logic if needed (wait, gesture.py flips it)
        # Actually gesture flip logic is: frame = cv2.flip(image, 1). 
        # But for UI display we want it to look like a mirror? Yes.
        
        img_surf = pygame.surfarray.make_surface(np.swapaxes(frame_rgb, 0, 1))
        
        x_pos = self.w - thumb_w - 20
        y_pos = self.h - thumb_h - 20
        
        # Frame border
        pygame.draw.rect(surface, (50, 50, 50), (x_pos-2, y_pos-2, thumb_w+4, thumb_h+4))
        surface.blit(img_surf, (x_pos, y_pos))

    def draw_game_over(self, surface, score):
        # Cinematic Overlay
        overlay = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220))
        surface.blit(overlay, (0, 0))
        
        # Grid Layout
        cx, cy = self.w // 2, self.h // 2
        
        title = self.font_digital_lg.render("SESSION TERMINATED", True, self.c_danger)
        surface.blit(title, (cx - title.get_width()//2, cy - 150))
        
        score_lbl = self.font_std_med.render("TOTAL DISTANCE", True, self.c_text_gray)
        score_val = self.font_digital_lg.render(f"{int(score)} M", True, self.c_text_white)
        
        surface.blit(score_lbl, (cx - score_lbl.get_width()//2, cy - 50))
        surface.blit(score_val, (cx - score_val.get_width()//2, cy))
        
        hint = self.font_std_med.render("OPEN HAND TO RESTART", True, self.c_accent_primary)
        surface.blit(hint, (cx - hint.get_width()//2, cy + 100))

