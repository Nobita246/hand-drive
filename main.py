import pygame
import sys
from gesture import HandGestureController
from car import PlayerCar
from track import Track
from ui import UI

# Constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("HandDrive - Gesture Racing")
        self.clock = pygame.time.Clock()
        
        # Subsystems
        self.gesture_ctrl = HandGestureController()
        self.ui = UI(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Game State
        self.state = "MENU" # MENU, PLAYING, GAME_OVER
        self.distance = 0
        
        # Load Assets
        try:
            self.player_img = pygame.image.load("assets/images/player.png").convert_alpha()
            self.bot_img = pygame.image.load("assets/images/bot.png").convert_alpha()
        except Exception as e:
            print(f"Warning: Could not load assets: {e}")
            self.player_img = None
            self.bot_img = None
        
        # Start Gesture Thread
        self.gesture_ctrl.start()

    def reset_game(self):
        self.track = Track(SCREEN_WIDTH, SCREEN_HEIGHT, self.bot_img)
        self.player = PlayerCar(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150, self.player_img)
        self.distance = 0

    def handle_input(self):
        # Update Gesture State
        g_state = self.gesture_ctrl.get_state()
        
        # Merge Keyboard Input (for fallback/debug)
        keys = pygame.key.get_pressed()
        
        # If no hand input, allow keyboard
        # Or just mix them. Keyboard overrides if pressed.
        if keys[pygame.K_LEFT]:
            g_state['steering'] = -1.0
        elif keys[pygame.K_RIGHT]:
            g_state['steering'] = 1.0
        # If no keyboard steering and no hand detected (or neutral), steering stays 0 (or whatever hand says)
        
        if keys[pygame.K_UP]:
            g_state['throttle'] = True
        
        if keys[pygame.K_DOWN]:
            g_state['brake'] = True
            
        if keys[pygame.K_SPACE]:
            g_state['nitro'] = True
            
        return g_state

    def run(self):
        running = True
        while running:
            # Event Handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        if self.state == "MENU": running = False
                        else: self.state = "MENU"
                    if event.key == pygame.K_s and self.state == "MENU":
                        self.reset_game()
                        self.state = "PLAYING"
                    if event.key == pygame.K_r and self.state == "GAME_OVER":
                        self.reset_game()
                        self.state = "PLAYING"

            # Logic & Rendering
            input_state = self.handle_input()
            
            if self.state == "MENU":
                self.ui.draw_menu(self.screen)
                self.ui.draw_webcam(self.screen, input_state['frame'])
                
                # Hand Gesture Start
                if input_state['throttle']: # Open hand to start
                    self.reset_game()
                    self.state = "PLAYING"
                    
            elif self.state == "PLAYING":
                # Updates
                self.player.update(input_state, SCREEN_WIDTH)
                self.track.update(self.player.speed)
                self.distance += self.player.speed / 10
                
                # Collision
                if self.track.check_collision(self.player.rect):
                    self.state = "GAME_OVER"
                    print("Collision detected!")
                
                # Drawing
                self.track.draw(self.screen)
                self.screen.blit(self.player.image, self.player.rect)
                self.ui.draw_hud(self.screen, self.player, input_state, self.distance)
                self.ui.draw_webcam(self.screen, input_state['frame'])
                
            elif self.state == "GAME_OVER":
                self.track.draw(self.screen) # Draw BG behind logic
                self.screen.blit(self.player.image, self.player.rect)
                self.ui.draw_game_over(self.screen, self.distance)
                self.ui.draw_webcam(self.screen, input_state['frame'])
                
                if input_state['throttle']: # Restart
                    self.reset_game()
                    self.state = "PLAYING"

            pygame.display.flip()
            self.clock.tick(FPS)

        # Cleanup
        self.gesture_ctrl.stop()
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
