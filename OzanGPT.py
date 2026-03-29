import pygame
import random
import math

pygame.init()

# Game Boy Screen Dimensions
GB_WIDTH = 160
GB_HEIGHT = 144
SCALE = 4
SCREEN_WIDTH = GB_WIDTH * SCALE
SCREEN_HEIGHT = GB_HEIGHT * SCALE + 200

# Game Boy Colors
GB_DARK = (15, 56, 15)
GB_GRAY = (48, 98, 48)
GB_LIGHT = (155, 188, 15)
GB_WHITE = (255, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 255, 0)
DARK_GRAY = (50, 50, 50)
LIGHT_GRAY = (80, 80, 80)

FPS = 20

class GameBoyScreen:
    """Main Game Boy display"""
    def __init__(self):
        self.surface = pygame.Surface((GB_WIDTH, GB_HEIGHT))
        self.surface.fill(GB_DARK)
    
    def fill(self, color):
        self.surface.fill(color)
    
    def draw_pixel(self, x, y, color):
        if 0 <= x < GB_WIDTH and 0 <= y < GB_HEIGHT:
            self.surface.set_at((x, y), color)
    
    def draw_rect(self, x, y, width, height, color, filled=True):
        if filled:
            pygame.draw.rect(self.surface, color, (x, y, width, height))
        else:
            pygame.draw.rect(self.surface, color, (x, y, width, height), 1)
    
    def draw_circle(self, x, y, radius, color):
        pygame.draw.circle(self.surface, color, (x, y), radius)
    
    def draw_line(self, x1, y1, x2, y2, color):
        pygame.draw.line(self.surface, color, (x1, y1), (x2, y2))
    
    def draw_text(self, text, x, y, color, size=1):
        """Draw simple pixel text"""
        font_map = {
            '0': '0011\n1001\n1001\n0110',
            '1': '0010\n0110\n0010\n0111',
            '2': '0110\n1001\n0100\n1111',
            '3': '1110\n0010\n1001\n0110',
            '4': '1001\n1111\n0001\n0001',
            '5': '1111\n1000\n0110\n1110',
            '6': '0110\n1000\n1110\n0110',
            '7': '1111\n0010\n0100\n1000',
            '8': '0110\n1001\n0110\n1001',
            '9': '0110\n1001\n0111\n0010',
            'A': '0110\n1001\n1111\n1001',
            'B': '1110\n1001\n1110\n1001',
            'C': '0111\n1000\n1000\n0111',
            'D': '1110\n1001\n1001\n1110',
            'E': '1111\n1000\n1100\n1111',
            'F': '1111\n1000\n1100\n1000',
            'G': '0111\n1000\n1011\n0111',
            'H': '1001\n1111\n1001\n1001',
            'I': '0111\n0010\n0010\n0111',
            'J': '1111\n0001\n0001\n1110',
            'K': '1001\n1010\n1100\n1010',
            'L': '1000\n1000\n1000\n1111',
            'M': '1001\n1111\n1001\n1001',
            'N': '1001\n1101\n1011\n1001',
            'O': '0110\n1001\n1001\n0110',
            'P': '1110\n1001\n1110\n1000',
            'Q': '0110\n1001\n1001\n0111',
            'R': '1110\n1001\n1110\n1010',
            'S': '0111\n1000\n0001\n1110',
            'T': '1111\n0010\n0010\n0010',
            'U': '1001\n1001\n1001\n0110',
            'V': '1001\n1001\n0110\n0010',
            'W': '1001\n1001\n1111\n1001',
            'X': '1001\n0110\n0110\n1001',
            'Y': '1001\n0110\n0010\n0010',
            'Z': '1111\n0010\n0100\n1111',
            ' ': '0000\n0000\n0000\n0000',
            '.': '0000\n0000\n0000\n0001',
            '!': '0010\n0010\n0010\n0000',
            ':': '0010\n0000\n0010\n0000',
            '-': '0000\n1111\n0000\n0000',
            '^': '0110\n1001\n0000\n0000',
            '/': '0001\n0010\n0100\n1000',
        }
        
        x_offset = 0
        for char in text.upper():
            if char in font_map:
                pattern = font_map[char]
                py = 0
                for line in pattern.split('\n'):
                    px = 0
                    for pixel in line:
                        if pixel == '1':
                            self.draw_pixel(x + x_offset + px, y + py, color)
                        px += size
                    py += size
            x_offset += 5 * size

class FlappyBird:
    def __init__(self):
        self.bird_x = 30
        self.bird_y = 70
        self.bird_velocity = 0
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.pipe_spawn_timer = 0
        self.running = True
    
    def reset(self):
        self.bird_y = 70
        self.bird_velocity = 0
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.pipe_spawn_timer = 0
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_SPACE] or keys[pygame.K_UP]:
            self.bird_velocity = -3
    
    def update(self):
        if not self.running:
            return
        
        self.bird_velocity += 0.2
        self.bird_y += self.bird_velocity
        
        if self.bird_y <= 0 or self.bird_y >= GB_HEIGHT - 8:
            self.game_over = True
            self.running = False
        
        self.pipe_spawn_timer += 1
        if self.pipe_spawn_timer > 80:
            gap = 30
            gap_y = random.randint(20, GB_HEIGHT - gap - 20)
            self.pipes.append({'x': GB_WIDTH, 'gap_y': gap_y, 'gap': gap, 'scored': False})
            self.pipe_spawn_timer = 0
        
        for pipe in self.pipes[:]:
            pipe['x'] -= 2
            
            if pipe['x'] < self.bird_x + 4 and pipe['x'] + 8 > self.bird_x - 4:
                if self.bird_y - 4 < pipe['gap_y'] or self.bird_y + 4 > pipe['gap_y'] + pipe['gap']:
                    self.game_over = True
                    self.running = False
            
            if pipe['x'] == self.bird_x - 4 and not pipe['scored']:
                self.score += 1
                pipe['scored'] = True
            
            if pipe['x'] < -10:
                self.pipes.remove(pipe)
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        screen.draw_rect(0, GB_HEIGHT - 10, GB_WIDTH, 10, GB_GRAY, filled=True)
        
        for pipe in self.pipes:
            screen.draw_rect(pipe['x'], 0, 8, pipe['gap_y'], GB_LIGHT, filled=True)
            screen.draw_rect(pipe['x'], pipe['gap_y'] + pipe['gap'], 8, GB_HEIGHT - pipe['gap_y'] - pipe['gap'] - 10, GB_LIGHT, filled=True)
        
        screen.draw_rect(self.bird_x - 4, self.bird_y - 4, 8, 8, GB_WHITE, filled=True)
        screen.draw_circle(self.bird_x - 2, self.bird_y - 2, 1, BLACK)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class Snake:
    def __init__(self):
        self.body = [(40, 40), (35, 40), (30, 40)]
        self.direction = (5, 0)
        self.next_direction = (5, 0)
        self.food = (100, 100)
        self.score = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.body = [(40, 40), (35, 40), (30, 40)]
        self.direction = (5, 0)
        self.next_direction = (5, 0)
        self.food = (random.randint(0, 31) * 5, random.randint(0, 27) * 5)
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_UP] and self.direction[1] == 0:
            self.next_direction = (0, -5)
        elif keys[pygame.K_DOWN] and self.direction[1] == 0:
            self.next_direction = (0, 5)
        elif keys[pygame.K_LEFT] and self.direction[0] == 0:
            self.next_direction = (-5, 0)
        elif keys[pygame.K_RIGHT] and self.direction[0] == 0:
            self.next_direction = (5, 0)
    
    def update(self):
        if not self.running:
            return
        
        self.direction = self.next_direction
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        
        if new_head[0] < 0 or new_head[0] >= GB_WIDTH or new_head[1] < 0 or new_head[1] >= GB_HEIGHT:
            self.game_over = True
            self.running = False
            return
        
        if new_head in self.body:
            self.game_over = True
            self.running = False
            return
        
        self.body.insert(0, new_head)
        
        if new_head == self.food:
            self.score += 1
            self.food = (random.randint(0, 31) * 5, random.randint(0, 27) * 5)
        else:
            self.body.pop()
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        screen.draw_rect(self.food[0], self.food[1], 5, 5, RED, filled=True)
        
        for i, segment in enumerate(self.body):
            color = GB_WHITE if i == 0 else GB_LIGHT
            screen.draw_rect(segment[0], segment[1], 5, 5, color, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class Tetris:
    def __init__(self):
        self.grid = [[0] * 10 for _ in range(20)]
        self.pieces = [
            [(0, 0), (1, 0), (0, 1), (1, 1)],
            [(0, 0), (1, 0), (2, 0), (3, 0)],
            [(0, 0), (1, 0), (2, 0), (2, 1)],
            [(0, 0), (1, 0), (2, 0), (0, 1)],
            [(1, 0), (2, 0), (0, 1), (1, 1)],
        ]
        self.current_piece = random.choice(self.pieces)
        self.piece_x = 3
        self.piece_y = 0
        self.score = 0
        self.game_over = False
        self.running = True
        self.fall_timer = 0
    
    def reset(self):
        self.grid = [[0] * 10 for _ in range(20)]
        self.current_piece = random.choice(self.pieces)
        self.piece_x = 3
        self.piece_y = 0
        self.score = 0
        self.game_over = False
        self.running = True
        self.fall_timer = 0
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.piece_x = max(0, self.piece_x - 1)
        if keys[pygame.K_RIGHT]:
            self.piece_x = min(9, self.piece_x + 1)
        if keys[pygame.K_DOWN]:
            self.piece_y += 1
    
    def can_place(self, x, y):
        for block in self.current_piece:
            bx, by = x + block[0], y + block[1]
            if bx < 0 or bx >= 10 or by >= 20:
                return False
            if by >= 0 and self.grid[by][bx]:
                return False
        return True
    
    def place_piece(self):
        for block in self.current_piece:
            bx, by = self.piece_x + block[0], self.piece_y + block[1]
            if by >= 0 and by < 20 and bx >= 0 and bx < 10:
                self.grid[by][bx] = 1
        
        lines_cleared = 0
        for y in range(20):
            if all(self.grid[y]):
                del self.grid[y]
                self.grid.insert(0, [0] * 10)
                lines_cleared += 1
        
        self.score += lines_cleared * 10
        self.current_piece = random.choice(self.pieces)
        self.piece_x = 3
        self.piece_y = 0
    
    def update(self):
        if not self.running:
            return
        
        self.fall_timer += 1
        if self.fall_timer > 30:
            if self.can_place(self.piece_x, self.piece_y + 1):
                self.piece_y += 1
            else:
                self.place_piece()
                if not self.can_place(self.piece_x, self.piece_y):
                    self.game_over = True
                    self.running = False
            self.fall_timer = 0
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for y in range(20):
            for x in range(10):
                if self.grid[y][x]:
                    screen.draw_rect(x * 8, y * 7, 7, 6, GB_LIGHT, filled=True)
                screen.draw_rect(x * 8, y * 7, 7, 6, GB_GRAY, filled=False)
        
        for block in self.current_piece:
            bx, by = (self.piece_x + block[0]) * 8, (self.piece_y + block[1]) * 7
            if 0 <= bx < GB_WIDTH and 0 <= by < GB_HEIGHT:
                screen.draw_rect(bx, by, 7, 6, GB_WHITE, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class PacMan:
    def __init__(self):
        self.pacman_x = 40
        self.pacman_y = 40
        self.pacman_dir = (1, 0)
        self.ghosts = [
            {'x': 70, 'y': 30, 'dir': (1, 0)},
            {'x': 70, 'y': 70, 'dir': (-1, 0)},
        ]
        self.pellets = [(x, y) for x in range(10, 150, 10) for y in range(10, 140, 10)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.move_timer = 0
    
    def reset(self):
        self.pacman_x = 40
        self.pacman_y = 40
        self.pacman_dir = (1, 0)
        self.ghosts = [
            {'x': 70, 'y': 30, 'dir': (1, 0)},
            {'x': 70, 'y': 70, 'dir': (-1, 0)},
        ]
        self.pellets = [(x, y) for x in range(10, 150, 10) for y in range(10, 140, 10)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.move_timer = 0
    
    def handle_input(self, keys):
        if keys[pygame.K_UP]:
            self.pacman_dir = (0, -1)
        elif keys[pygame.K_DOWN]:
            self.pacman_dir = (0, 1)
        elif keys[pygame.K_LEFT]:
            self.pacman_dir = (-1, 0)
        elif keys[pygame.K_RIGHT]:
            self.pacman_dir = (1, 0)
    
    def update(self):
        if not self.running:
            return
        
        self.move_timer += 1
        if self.move_timer < 5:
            return
        self.move_timer = 0
        
        self.pacman_x += self.pacman_dir[0] * 5
        self.pacman_y += self.pacman_dir[1] * 5
        
        self.pacman_x = max(0, min(GB_WIDTH - 1, self.pacman_x))
        self.pacman_y = max(0, min(GB_HEIGHT - 1, self.pacman_y))
        
        if (self.pacman_x, self.pacman_y) in self.pellets:
            self.pellets.remove((self.pacman_x, self.pacman_y))
            self.score += 1
        
        for ghost in self.ghosts:
            ghost['x'] += ghost['dir'][0] * 5
            ghost['y'] += ghost['dir'][1] * 5
            
            if ghost['x'] < 0 or ghost['x'] > GB_WIDTH:
                ghost['dir'] = (-ghost['dir'][0], ghost['dir'][1])
                ghost['x'] = max(0, min(GB_WIDTH - 1, ghost['x']))
            if ghost['y'] < 0 or ghost['y'] > GB_HEIGHT:
                ghost['dir'] = (ghost['dir'][0], -ghost['dir'][1])
                ghost['y'] = max(0, min(GB_HEIGHT - 1, ghost['y']))
            
            if abs(self.pacman_x - ghost['x']) < 10 and abs(self.pacman_y - ghost['y']) < 10:
                self.game_over = True
                self.running = False
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for pellet in self.pellets:
            screen.draw_circle(pellet[0], pellet[1], 1, GB_LIGHT)
        
        screen.draw_circle(self.pacman_x, self.pacman_y, 5, GB_WHITE)
        
        for ghost in self.ghosts:
            screen.draw_rect(ghost['x'] - 4, ghost['y'] - 4, 8, 8, RED, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class Breakout:
    def __init__(self):
        self.paddle_x = 60
        self.paddle_y = GB_HEIGHT - 10
        self.ball_x = 80
        self.ball_y = 60
        self.ball_vx = 2
        self.ball_vy = -2
        self.bricks = [(x, y) for x in range(0, GB_WIDTH, 20) for y in range(10, 50, 10)]
        self.score = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.paddle_x = 60
        self.ball_x = 80
        self.ball_y = 60
        self.ball_vx = 2
        self.ball_vy = -2
        self.bricks = [(x, y) for x in range(0, GB_WIDTH, 20) for y in range(10, 50, 10)]
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.paddle_x = max(0, self.paddle_x - 5)
        if keys[pygame.K_RIGHT]:
            self.paddle_x = min(GB_WIDTH - 20, self.paddle_x + 5)
    
    def update(self):
        if not self.running:
            return
        
        self.ball_x += self.ball_vx
        self.ball_y += self.ball_vy
        
        if self.ball_x <= 0 or self.ball_x >= GB_WIDTH:
            self.ball_vx = -self.ball_vx
        if self.ball_y <= 0:
            self.ball_vy = -self.ball_vy
        
        if self.ball_y >= GB_HEIGHT:
            self.game_over = True
            self.running = False
        
        if (self.paddle_x < self.ball_x < self.paddle_x + 20 and self.paddle_y - 5 < self.ball_y < self.paddle_y + 5):
            self.ball_vy = -self.ball_vy
        
        for brick in self.bricks[:]:
            if (brick[0] < self.ball_x < brick[0] + 20 and brick[1] < self.ball_y < brick[1] + 10):
                self.bricks.remove(brick)
                self.ball_vy = -self.ball_vy
                self.score += 1
                break
        
        if not self.bricks:
            self.game_over = True
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for brick in self.bricks:
            screen.draw_rect(brick[0], brick[1], 20, 10, GB_LIGHT, filled=True)
        
        screen.draw_rect(self.paddle_x, self.paddle_y, 20, 5, GB_WHITE, filled=True)
        screen.draw_circle(int(self.ball_x), int(self.ball_y), 2, GB_WHITE)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            if not self.bricks:
                screen.draw_text("WON", 60, 60, GREEN, size=1)
            else:
                screen.draw_text("OVER", 60, 60, RED, size=1)

class SpaceInvaders:
    def __init__(self):
        self.player_x = 70
        self.player_y = GB_HEIGHT - 15
        self.enemies = [(30 + i * 20, 10 + j * 15) for i in range(5) for j in range(2)]
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.running = True
        self.fire_timer = 0
    
    def reset(self):
        self.player_x = 70
        self.enemies = [(30 + i * 20, 10 + j * 15) for i in range(5) for j in range(2)]
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.running = True
        self.fire_timer = 0
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.player_x = max(0, self.player_x - 5)
        if keys[pygame.K_RIGHT]:
            self.player_x = min(GB_WIDTH - 10, self.player_x + 5)
        if keys[pygame.K_SPACE]:
            if self.fire_timer <= 0:
                self.bullets.append({'x': self.player_x + 5, 'y': self.player_y})
                self.fire_timer = 10
    
    def update(self):
        if not self.running:
            return
        
        self.fire_timer -= 1
        
        for bullet in self.bullets[:]:
            bullet['y'] -= 3
            if bullet['y'] < 0:
                self.bullets.remove(bullet)
                continue
            
            for enemy in self.enemies[:]:
                if abs(bullet['x'] - enemy[0]) < 8 and abs(bullet['y'] - enemy[1]) < 8:
                    if enemy in self.enemies:
                        self.enemies.remove(enemy)
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    self.score += 1
                    break
        
        for i, enemy in enumerate(self.enemies):
            ex, ey = enemy
            new_x = ex + (1 if i % 2 == 0 else -1) * 1
            if new_x < 0 or new_x > GB_WIDTH:
                for j in range(len(self.enemies)):
                    ex, ey = self.enemies[j]
                    self.enemies[j] = (ex, ey + 10)
            else:
                self.enemies[i] = (new_x, ey)
            
            if ey > self.player_y:
                self.game_over = True
                self.running = False
        
        if not self.enemies:
            self.game_over = True
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for bullet in self.bullets:
            screen.draw_rect(int(bullet['x']), int(bullet['y']), 2, 5, GB_WHITE, filled=True)
        
        for enemy in self.enemies:
            screen.draw_rect(enemy[0] - 4, enemy[1], 8, 8, RED, filled=True)
        
        screen.draw_rect(self.player_x, self.player_y, 10, 8, GB_WHITE, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            if not self.enemies:
                screen.draw_text("WON", 60, 60, GREEN, size=1)
            else:
                screen.draw_text("OVER", 60, 60, RED, size=1)

class Pong:
    def __init__(self):
        self.paddle_left_y = 60
        self.paddle_right_y = 60
        self.ball_x = 80
        self.ball_y = 72
        self.ball_vx = 2
        self.ball_vy = 1
        self.score_left = 0
        self.score_right = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.paddle_left_y = 60
        self.paddle_right_y = 60
        self.ball_x = 80
        self.ball_y = 72
        self.ball_vx = 2
        self.ball_vy = 1
        self.score_left = 0
        self.score_right = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_UP]:
            self.paddle_left_y = max(0, self.paddle_left_y - 5)
        if keys[pygame.K_DOWN]:
            self.paddle_left_y = min(GB_HEIGHT - 30, self.paddle_left_y + 5)
    
    def update(self):
        if not self.running:
            return
        
        self.ball_x += self.ball_vx
        self.ball_y += self.ball_vy
        
        if self.ball_y <= 0 or self.ball_y >= GB_HEIGHT:
            self.ball_vy = -self.ball_vy
        
        self.paddle_right_y = max(0, min(GB_HEIGHT - 30, self.ball_y - 15))
        
        if self.ball_x < 10 and self.paddle_left_y < self.ball_y < self.paddle_left_y + 30:
            self.ball_vx = 2
        
        if self.ball_x > GB_WIDTH - 10 and self.paddle_right_y < self.ball_y < self.paddle_right_y + 30:
            self.ball_vx = -2
        
        if self.ball_x < 0:
            self.score_right += 1
            self.reset_ball()
        if self.ball_x > GB_WIDTH:
            self.score_left += 1
            self.reset_ball()
    
    def reset_ball(self):
        self.ball_x = 80
        self.ball_y = 72
        self.ball_vx = 2
        self.ball_vy = 1
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        screen.draw_rect(5, self.paddle_left_y, 3, 30, GB_WHITE, filled=True)
        screen.draw_rect(GB_WIDTH - 8, self.paddle_right_y, 3, 30, GB_WHITE, filled=True)
        screen.draw_circle(int(self.ball_x), int(self.ball_y), 2, GB_WHITE)
        
        screen.draw_text(f"{self.score_left} {self.score_right}", 65, 5, GB_WHITE, size=1)

class Asteroids:
    def __init__(self):
        self.ship_x = GB_WIDTH // 2
        self.ship_y = GB_HEIGHT // 2
        self.ship_angle = 0
        self.asteroids = [(50 + i * 30, 30 + i * 20) for i in range(3)]
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.ship_x = GB_WIDTH // 2
        self.ship_y = GB_HEIGHT // 2
        self.ship_angle = 0
        self.asteroids = [(50 + i * 30, 30 + i * 20) for i in range(3)]
        self.bullets = []
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.ship_angle += 5
        if keys[pygame.K_RIGHT]:
            self.ship_angle -= 5
        if keys[pygame.K_SPACE]:
            rad = math.radians(self.ship_angle)
            bx = self.ship_x + 8 * math.cos(rad)
            by = self.ship_y + 8 * math.sin(rad)
            self.bullets.append({'x': bx, 'y': by, 'vx': 3 * math.cos(rad), 'vy': 3 * math.sin(rad)})
    
    def update(self):
        if not self.running:
            return
        
        for bullet in self.bullets[:]:
            bullet['x'] += bullet['vx']
            bullet['y'] += bullet['vy']
            
            if bullet['x'] < 0 or bullet['x'] > GB_WIDTH or bullet['y'] < 0 or bullet['y'] > GB_HEIGHT:
                self.bullets.remove(bullet)
                continue
            
            for asteroid in self.asteroids[:]:
                if abs(bullet['x'] - asteroid[0]) < 8 and abs(bullet['y'] - asteroid[1]) < 8:
                    if asteroid in self.asteroids:
                        self.asteroids.remove(asteroid)
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    self.score += 1
                    break
        
        if not self.asteroids:
            self.game_over = True
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        rad = math.radians(self.ship_angle)
        screen.draw_circle(int(self.ship_x), int(self.ship_y), 4, GB_WHITE)
        screen.draw_line(int(self.ship_x), int(self.ship_y), 
                        int(self.ship_x + 8 * math.cos(rad)), 
                        int(self.ship_y + 8 * math.sin(rad)), GB_WHITE)
        
        for bullet in self.bullets:
            screen.draw_circle(int(bullet['x']), int(bullet['y']), 1, GB_LIGHT)
        
        for asteroid in self.asteroids:
            screen.draw_circle(asteroid[0], asteroid[1], 6, GB_LIGHT)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("WON", 60, 60, GREEN, size=1)

class DoodleJump:
    def __init__(self):
        self.player_x = GB_WIDTH // 2
        self.player_y = GB_HEIGHT - 20
        self.player_vy = 0
        self.platforms = [(40 + i * 30, GB_HEIGHT - 20 - i * 20) for i in range(8)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.enemies = [(70, 50), (60, 80)]
    
    def reset(self):
        self.player_x = GB_WIDTH // 2
        self.player_y = GB_HEIGHT - 20
        self.player_vy = 0
        self.platforms = [(40 + i * 30, GB_HEIGHT - 20 - i * 20) for i in range(8)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.enemies = [(70, 50), (60, 80)]
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.player_x = max(0, self.player_x - 3)
        if keys[pygame.K_RIGHT]:
            self.player_x = min(GB_WIDTH - 8, self.player_x + 3)
    
    def update(self):
        if not self.running:
            return
        
        self.player_vy += 0.3
        self.player_y += self.player_vy
        
        for platform in self.platforms:
            if (abs(self.player_x - platform[0]) < 10 and 
                abs(self.player_y - platform[1]) < 8 and 
                self.player_vy > 0):
                self.player_vy = -5
                self.score += 1
                new_platform = (random.randint(10, GB_WIDTH - 10), platform[1] - 60)
                self.platforms.append(new_platform)
        
        self.platforms = [p for p in self.platforms if p[1] < GB_HEIGHT + 20]
        
        for enemy in self.enemies:
            if abs(self.player_x - enemy[0]) < 8 and abs(self.player_y - enemy[1]) < 8:
                self.game_over = True
                self.running = False
        
        if self.player_y > GB_HEIGHT:
            self.game_over = True
            self.running = False
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for platform in self.platforms:
            screen.draw_rect(platform[0] - 8, platform[1], 16, 4, GB_LIGHT, filled=True)
        
        for enemy in self.enemies:
            screen.draw_rect(enemy[0] - 4, enemy[1] - 4, 8, 8, RED, filled=True)
        
        screen.draw_rect(self.player_x - 4, self.player_y - 4, 8, 8, GB_WHITE, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class MemoryGame:
    def __init__(self):
        self.grid = [[random.randint(0, 1) for _ in range(4)] for _ in range(4)]
        self.shown = [[False for _ in range(4)] for _ in range(4)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.reveal_timer = 100
    
    def reset(self):
        self.grid = [[random.randint(0, 1) for _ in range(4)] for _ in range(4)]
        self.shown = [[False for _ in range(4)] for _ in range(4)]
        self.score = 0
        self.game_over = False
        self.running = True
        self.reveal_timer = 100
    
    def handle_input(self, keys):
        pass
    
    def update(self):
        if not self.running:
            return
        
        self.reveal_timer -= 1
        if self.reveal_timer <= 0:
            self.game_over = True
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for y in range(4):
            for x in range(4):
                color = GB_LIGHT if self.grid[y][x] == 1 else GB_GRAY
                screen.draw_rect(x * 40, y * 36, 38, 34, color, filled=True)
        
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        screen.draw_text(f"T:{self.reveal_timer // 10}", 90, 5, GB_WHITE, size=1)

class Minesweeper:
    def __init__(self):
        self.grid = [[random.randint(0, 1) for _ in range(5)] for _ in range(5)]
        self.revealed = [[False for _ in range(5)] for _ in range(5)]
        self.score = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.grid = [[random.randint(0, 1) for _ in range(5)] for _ in range(5)]
        self.revealed = [[False for _ in range(5)] for _ in range(5)]
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        pass
    
    def update(self):
        if not self.running:
            return
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        
        for y in range(5):
            for x in range(5):
                color = GB_WHITE if self.grid[y][x] == 1 else GB_LIGHT
                screen.draw_rect(x * 30, y * 28, 28, 26, color, filled=True)
        
        screen.draw_text("MINES", 55, 80, GB_WHITE, size=1)
        screen.draw_text(f"S:{self.score}", 60, 100, GB_WHITE, size=1)

class Pinball:
    def __init__(self):
        self.ball_x = GB_WIDTH // 2
        self.ball_y = GB_HEIGHT // 2
        self.ball_vy = 0
        self.paddle_x = 50
        self.score = 0
        self.game_over = False
        self.running = True
    
    def reset(self):
        self.ball_x = GB_WIDTH // 2
        self.ball_y = GB_HEIGHT // 2
        self.ball_vy = 0
        self.paddle_x = 50
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.paddle_x = max(0, self.paddle_x - 5)
        if keys[pygame.K_RIGHT]:
            self.paddle_x = min(GB_WIDTH - 20, self.paddle_x + 5)
    
    def update(self):
        if not self.running:
            return
        
        self.ball_vy += 0.2
        self.ball_y += self.ball_vy
        
        if self.ball_x <= 0 or self.ball_x >= GB_WIDTH:
            self.ball_x = max(0, min(GB_WIDTH - 1, self.ball_x))
        
        if self.ball_y >= GB_HEIGHT:
            self.game_over = True
            self.running = False
            return
        
        if (self.paddle_x < self.ball_x < self.paddle_x + 20 and 
            self.ball_y > GB_HEIGHT - 30):
            self.ball_vy = -5
            self.score += 10
    
    def draw(self, screen):
        screen.fill(GB_DARK)
        screen.draw_circle(int(self.ball_x), int(self.ball_y), 3, GB_WHITE)
        screen.draw_rect(self.paddle_x, GB_HEIGHT - 20, 20, 5, GB_WHITE, filled=True)
        screen.draw_text(f"S:{self.score}", 5, 5, GB_WHITE, size=1)
        
        if self.game_over:
            screen.draw_text("OVER", 60, 60, RED, size=1)

class Button:
    def __init__(self, x, y, radius, color, label, description="", action=None):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.label = label
        self.description = description
        self.action = action
        self.hover = False
    
    def check_click(self, mouse_pos):
        dist = math.sqrt((mouse_pos[0] - self.x) ** 2 + (mouse_pos[1] - self.y) ** 2)
        return dist <= self.radius
    
    def check_hover(self, mouse_pos):
        dist = math.sqrt((mouse_pos[0] - self.x) ** 2 + (mouse_pos[1] - self.y) ** 2)
        self.hover = dist <= self.radius
    
    def draw(self, screen):
        color = tuple(min(255, c + 40) for c in self.color) if self.hover else self.color
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), int(self.radius))
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), int(self.radius), 2)
        
        font = pygame.font.Font(None, 12)
        text = font.render(self.label, True, WHITE)
        screen.blit(text, (int(self.x - text.get_width() // 2), int(self.y - text.get_height() // 2)))
        
        if self.description:
            desc_font = pygame.font.Font(None, 11)
            desc_text = desc_font.render(self.description, True, LIGHT_GRAY)
            screen.blit(desc_text, (int(self.x - desc_text.get_width() // 2), int(self.y + self.radius + 15)))

class GameBoy:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🎮 Game Boy Ultimate - 12 GAMES")
        self.clock = pygame.time.Clock()
        
        self.gb_screen = GameBoyScreen()
        self.games = {
            0: FlappyBird(),
            1: Snake(),
            2: Tetris(),
            3: PacMan(),
            4: Breakout(),
            5: SpaceInvaders(),
            6: Pong(),
            7: Asteroids(),
            8: DoodleJump(),
            9: MemoryGame(),
            10: Minesweeper(),
            11: Pinball()
        }
        self.current_game = 0
        self.game_names = [
            "FLAPPYBIRD",
            "SNAKE",
            "TETRIS",
            "PACMAN",
            "BREAKOUT",
            "SPACEINV",
            "PONG",
            "ASTEROIDS",
            "DOODLEJMP",
            "MEMORY",
            "MINESWEEP",
            "PINBALL"
        ]
        self.state = "menu"
        self.menu_selection = 0
        self.input_delay = 0
        self.menu_scroll = 0
        self.max_visible_items = 6
        self.power_on = True
        
        controller_y = GB_HEIGHT * SCALE + 100
        
        self.up_button = Button(60, controller_y - 30, 15, LIGHT_GRAY, "↑", "UP")
        self.down_button = Button(60, controller_y + 30, 15, LIGHT_GRAY, "↓", "DOWN")
        self.left_button = Button(30, controller_y, 15, LIGHT_GRAY, "←", "LEFT")
        self.right_button = Button(90, controller_y, 15, LIGHT_GRAY, "→", "RIGHT")
        
        self.jump_button = Button(SCREEN_WIDTH - 120, controller_y, 20, (100, 200, 100), "A", "JUMP")
        self.menu_button = Button(SCREEN_WIDTH - 180, controller_y, 20, (200, 100, 100), "B", "MENU")
        self.start_button = Button(SCREEN_WIDTH - 240, controller_y, 20, (100, 150, 200), "ST", "START")
        self.power_button = Button(SCREEN_WIDTH - 50, controller_y + 80, 18, (0, 200, 0), "P", "POWER")
        
        self.buttons = [self.up_button, self.down_button, self.left_button, self.right_button,
                       self.jump_button, self.menu_button, self.start_button, self.power_button]
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == "playing":
                        self.state = "menu"
                        self.menu_selection = 0
                        self.menu_scroll = 0
                if event.key == pygame.K_p:
                    self.power_on = not self.power_on
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self.handle_button_click(mouse_pos)
        return True
    
    def handle_button_click(self, mouse_pos):
        for button in self.buttons:
            if button.check_click(mouse_pos):
                if button == self.up_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP))
                elif button == self.down_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_DOWN))
                elif button == self.left_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT))
                elif button == self.right_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT))
                elif button == self.jump_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
                elif button == self.menu_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))
                elif button == self.start_button:
                    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
                elif button == self.power_button:
                    self.power_on = not self.power_on
                break
    
    def update(self):
        if not self.power_on:
            return
        
        keys = pygame.key.get_pressed()
        
        self.input_delay = max(0, self.input_delay - 1)
        
        if self.state == "menu":
            if keys[pygame.K_UP] and self.input_delay <= 0:
                self.menu_selection = (self.menu_selection - 1) % len(self.games)
                self.input_delay = 5
                
                if self.menu_selection < self.menu_scroll:
                    self.menu_scroll = self.menu_selection
            
            if keys[pygame.K_DOWN] and self.input_delay <= 0:
                self.menu_selection = (self.menu_selection + 1) % len(self.games)
                self.input_delay = 5
                
                if self.menu_selection >= self.menu_scroll + self.max_visible_items:
                    self.menu_scroll = self.menu_selection - self.max_visible_items + 1
            
            if keys[pygame.K_SPACE]:
                self.current_game = self.menu_selection
                self.games[self.current_game].reset()
                self.state = "playing"
        
        elif self.state == "playing":
            game = self.games[self.current_game]
            game.handle_input(keys)
            game.update()
            
            if game.game_over:
                if keys[pygame.K_SPACE]:
                    game.reset()
    
    def draw_menu(self):
        self.gb_screen.fill(GB_DARK)
        self.gb_screen.draw_text("GAMEBOY", 25, 8, GB_WHITE, size=1)
        self.gb_screen.draw_text("ULTIMATE", 20, 17, GB_LIGHT, size=1)
        
        self.gb_screen.draw_line(0, 30, GB_WIDTH, 30, GB_GRAY)
        
        y = 37
        for i in range(self.menu_scroll, min(self.menu_scroll + self.max_visible_items, len(self.game_names))):
            color = GB_WHITE if i == self.menu_selection else GB_GRAY
            marker = ">" if i == self.menu_selection else " "
            display_name = self.game_names[i][:9]
            self.gb_screen.draw_text(marker + display_name, 5, y, color, size=1)
            y += 14
        
        if self.menu_scroll > 0:
            self.gb_screen.draw_text("UP", 130, 35, GB_LIGHT, size=1)
        if self.menu_scroll < len(self.game_names) - self.max_visible_items:
            self.gb_screen.draw_text("DOWN", 120, GB_HEIGHT - 10, GB_LIGHT, size=1)
        
        self.gb_screen.draw_line(0, GB_HEIGHT - 12, GB_WIDTH, GB_HEIGHT - 12, GB_GRAY)
        self.gb_screen.draw_text("SPACE", 50, GB_HEIGHT - 8, GB_LIGHT, size=1)
    
    def draw_game(self):
        game = self.games[self.current_game]
        game.draw(self.gb_screen)
    
    def draw_controller(self):
        controller_y = GB_HEIGHT * SCALE + 100
        
        dpad_x = 60
        pygame.draw.rect(self.screen, LIGHT_GRAY, (dpad_x - 40, controller_y - 40, 80, 80), 3)
        
        for button in [self.up_button, self.down_button, self.left_button, self.right_button]:
            button.check_hover(pygame.mouse.get_pos())
            button.draw(self.screen)
        
        for button in [self.jump_button, self.menu_button, self.start_button, self.power_button]:
            button.check_hover(pygame.mouse.get_pos())
            button.draw(self.screen)
        
        info_font = pygame.font.Font(None, 13)
        info_y = controller_y - 60
        info_texts = [
            "KEYBOARD / MOUSE CONTROLS:",
            "ARROWS or D-PAD: Navigate",
            "A BUTTON or SPACE: Jump/Select",
            "B BUTTON or ESC: Back to Menu",
            "START BUTTON: Play Game",
            "POWER or P: Turn ON/OFF"
        ]
        
        for i, text in enumerate(info_texts):
            text_surface = info_font.render(text, True, WHITE)
            self.screen.blit(text_surface, (20, info_y + i * 16))
    
    def draw(self):
        self.screen.fill(DARK_GRAY)
        
        if self.power_on:
            if self.state == "menu":
                self.draw_menu()
            else:
                self.draw_game()
        else:
            self.gb_screen.fill((20, 20, 20))
            power_font = pygame.font.Font(None, 40)
            power_text = power_font.render("POWER OFF", True, RED)
            self.gb_screen.surface.blit(power_text, (30, 60))
        
        scaled_surface = pygame.transform.scale(self.gb_screen.surface, 
                                               (SCREEN_WIDTH, GB_HEIGHT * SCALE))
        
        self.screen.blit(scaled_surface, (0, 0))
        
        pygame.draw.rect(self.screen, (100, 100, 100), (0, 0, SCREEN_WIDTH, GB_HEIGHT * SCALE), 12)
        
        pygame.draw.rect(self.screen, DARK_GRAY, (0, GB_HEIGHT * SCALE, SCREEN_WIDTH, 200))
        pygame.draw.rect(self.screen, LIGHT_GRAY, (0, GB_HEIGHT * SCALE, SCREEN_WIDTH, 200), 3)
        
        self.draw_controller()
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()

if __name__ == "__main__":
    gameboy = GameBoy()
    gameboy.run()
