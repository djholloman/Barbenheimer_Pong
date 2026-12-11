
import pygame
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
BALL_SPEED_X, BALL_SPEED_Y = 6, 6
PADDLE_SPEED = 8

# Colors (Barbenheimer Theme)
BARBIE_PINK = (255, 105, 180)
OPPY_BLACK = (20, 20, 20)
OPPY_ORANGE = (255, 69, 0)
WHITE = (255, 255, 255)

# Screen setup
screen = pygame.display.set_output_size((WIDTH, HEIGHT)) if hasattr(pygame.display, 'set_output_size') else pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Barbenheimer Pong: Barbie vs. Oppenheimer")

# Game objects
ball = pygame.Rect(WIDTH // 2 - 15, HEIGHT // 2 - 15, 30, 30)
barbie_paddle = pygame.Rect(30, HEIGHT // 2 - 60, 15, 120)
oppenheimer_paddle = pygame.Rect(WIDTH - 45, HEIGHT // 2 - 60, 15, 120)

# Scores
barbie_score = 0
oppenheimer_score = 0
font = pygame.font.Font(None, 60)

# Game speed controller
clock = pygame.time.Clock()

# Movement directions
ball_dx = BALL_SPEED_X
ball_dy = BALL_SPEED_Y

print("Game started! Focus on the Pygame window to play.")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keys handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and barbie_paddle.top > 0:
        barbie_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_s] and barbie_paddle.bottom < HEIGHT:
        barbie_paddle.y += PADDLE_SPEED
    if keys[pygame.K_UP] and oppenheimer_paddle.top > 0:
        oppenheimer_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN] and oppenheimer_paddle.bottom < HEIGHT:
        oppenheimer_paddle.y += PADDLE_SPEED

    # Ball movement
    ball.x += ball_dx
    ball.y += ball_dy

    # Ball collision (Top / Bottom)
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_dy *= -1

    # Ball collision (Paddles)
    if ball.colliderect(barbie_paddle) or ball.colliderect(oppenheimer_paddle):
        ball_dx *= -1.1  # Speed up slightly on hits

    # Out of bounds (Scoring)
    if ball.left <= 0:
        oppenheimer_score += 1
        ball.x, ball.y = WIDTH // 2 - 15, HEIGHT // 2 - 15
        ball_dx = BALL_SPEED_X
    if ball.right >= WIDTH:
        barbie_score += 1
        ball.x, ball.y = WIDTH // 2 - 15, HEIGHT // 2 - 15
        ball_dx = -BALL_SPEED_X

    # Drawing
    screen.fill(OPPY_BLACK)
    
    # Split screen line: Pink on left, Orange on right
    pygame.draw.rect(screen, BARBIE_PINK, (0, 0, WIDTH // 2, HEIGHT))
    pygame.draw.rect(screen, OPPY_BLACK, (WIDTH // 2, 0, WIDTH // 2, HEIGHT))
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 5)

    # Draw paddles and ball
    pygame.draw.rect(screen, WHITE, barbie_paddle)
    pygame.draw.rect(screen, OPPY_ORANGE, oppenheimer_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)

    # Score board
    barbie_text = font.render(str(barbie_score), True, OPPY_BLACK)
    oppy_text = font.render(str(oppenheimer_score), True, BARBIE_PINK)
    screen.blit(barbie_text, (WIDTH // 4, 30))
    screen.blit(oppy_text, (3 * WIDTH // 4, 30))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
