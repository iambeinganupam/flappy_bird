import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT =    1200, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Clock and font
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Bird settings
bird_x = 50
bird_y = HEIGHT // 2
bird_velocity = 0
gravity = 0.5
jump = -8

# Bird Image
bird_img = pygame.image.load("flapbird.png").convert_alpha() 
bird_img = pygame.transform.scale(bird_img, (80, 60)) # resize to fit 
bird_rect = bird_img.get_rect(center=(bird_x, bird_y))

# Pipes
pipe_width = 60
pipe_gap = 180
pipe_velocity = -3
pipes = []

# Score
score = 0
scored_pipes = []

# Game states
HOME = "home"
PLAYING = "playing"
GAME_OVER = "game_over"
game_state = HOME


def draw_bird(x, y):
    screen.blit(bird_img, (x - bird_img.get_width() // 2, y - bird_img.get_height() // 2))


def create_pipe():
    height = random.randint(100, 400)
    top_pipe = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom_pipe = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top_pipe, bottom_pipe


def move_pipes(pipes):
    for pipe in pipes:
        pipe.x += pipe_velocity
    return [pipe for pipe in pipes if pipe.x + pipe_width > 0]


def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)


def check_collision(pipes, bird_rect):
    if bird_rect.top <= 0 or bird_rect.bottom >= HEIGHT:
        return True
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return True
    return False


def draw_text(text, size, color, y_offset=0):
    font_used = pygame.font.SysFont(None, size)
    text_surface = font_used.render(text, True, color)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(text_surface, text_rect)


def reset_game():
    global bird_y, bird_velocity, pipes, score, scored_pipes
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = []
    score = 0
    scored_pipes = []


# Main loop
running = True
frame_count = 0

while running:
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- HOME SCREEN ---
        if game_state == HOME:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_state = PLAYING
                reset_game()

        # --- GAME PLAY ---
        elif game_state == PLAYING:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bird_velocity = jump

        # --- GAME OVER SCREEN ---
        elif game_state == GAME_OVER:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_state = HOME  # Return to home screen

    # --- HOME SCREEN ---
    if game_state == HOME:
        draw_text("Flappy Bird", 70, WHITE, -100)
        draw_text("Press SPACE to Start", 35, WHITE, 30)
        pygame.display.update()
        clock.tick(60)
        continue

    # --- PLAYING STATE ---
    if game_state == PLAYING:
        # Bird physics
        bird_velocity += gravity
        bird_y += bird_velocity
        bird_rect.center = (bird_x, bird_y) # type: ignore

        # Pipes
        if frame_count % 90 == 0:
            pipes.extend(create_pipe())

        pipes = move_pipes(pipes)
        draw_pipes(pipes)

        # Collision
        if check_collision(pipes, bird_rect):
            game_state = GAME_OVER
            continue

        # Scoring
        for i in range(0, len(pipes), 2):  # check only top pipes
            pipe = pipes[i]
            if pipe.x + pipe_width < bird_x and pipe not in scored_pipes:
                score += 1
                scored_pipes.append(pipe)

        # Draw bird
        draw_bird(bird_x, bird_y)

        # Show score
        text = font.render(f"Score: {int(score)}", True, WHITE)
        screen.blit(text, (10, 10))

        frame_count += 1

    # --- GAME OVER SCREEN ---
    elif game_state == GAME_OVER:
        draw_text("Game Over!", 70, WHITE, -50)
        draw_text(f"Final Score: {score}", 40, WHITE, 20)
        draw_text("Press SPACE to go Home", 30, WHITE, 80)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
