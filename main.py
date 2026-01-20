import pygame
import random
import math
import sys

pygame.init()

# ---------------- CONFIG ----------------
WIDTH, HEIGHT = 640, 480
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Robot vs Aliens")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 150, 255)
RED = (200, 50, 50)

# Fonts
title_font = pygame.font.Font(None, 64)
button_font = pygame.font.Font(None, 36)
hud_font = pygame.font.Font(None, 28)

# Load images
robot = pygame.image.load("robot.png")
alien_image = pygame.image.load("alien.png")

# Bullet config
BULLET_SPEED = 2

# ---------------- UTIL ----------------
def is_collision(x1, y1, x2, y2, threshold=40):
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2) < threshold


# ---------------- MAIN MENU ----------------
def main_menu():
    while True:
        window.fill(BLACK)

        title = title_font.render("Robot vs Aliens", True, WHITE)
        window.blit(title, title.get_rect(center=(WIDTH // 2, 100)))

        start_btn = pygame.Rect(220, 200, 200, 50)
        quit_btn = pygame.Rect(220, 280, 200, 50)

        pygame.draw.rect(window, BLUE, start_btn)
        pygame.draw.rect(window, RED, quit_btn)

        window.blit(button_font.render("START GAME", True, WHITE),
                    button_font.render("START GAME", True, WHITE).get_rect(center=start_btn.center))

        window.blit(button_font.render("QUIT", True, WHITE),
                    button_font.render("QUIT", True, WHITE).get_rect(center=quit_btn.center))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_btn.collidepoint(event.pos):
                    game_loop()
                if quit_btn.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        pygame.display.flip()
        clock.tick(60)


# ---------------- GAME LOOP ----------------
def game_loop():
    # Robot
    x = random.randint(0, WIDTH - robot.get_width())
    y = random.randint(0, HEIGHT - robot.get_height())

    base_speed = 1.5
    speed_increment = 0.1
    max_speed = 7

    velocity_x = base_speed
    velocity_y = base_speed

    # Game state
    score = 0
    game_over = False

    # Enemies
    enemies = []
    for _ in range(random.randint(5, 8)):
        enemies.append({
            'x': random.randint(0, WIDTH - alien_image.get_width()),
            'y': random.randint(0, HEIGHT - alien_image.get_height())
        })

    bullets = []

    while True:
        # -------- EVENTS --------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        if not game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and x > 0:
                x -= 2
            if keys[pygame.K_RIGHT] and x < WIDTH - robot.get_width():
                x += 2

            # Random alien fires bullet
            if enemies and random.randint(1, 120) == 1:
                shooter = random.choice(enemies)
                bullets.append({
                    'x': shooter['x'] + alien_image.get_width() // 2,
                    'y': shooter['y'] + alien_image.get_height()
                })

        # -------- UPDATE --------
        if not game_over:
            # Move robot
            x += velocity_x
            y += velocity_y

            if x <= 0 or x + robot.get_width() >= WIDTH:
                velocity_x *= -1
            if y <= 0 or y + robot.get_height() >= HEIGHT:
                velocity_y *= -1

            # Enemy collision
            for i in range(len(enemies) - 1, -1, -1):
                ex, ey = enemies[i]['x'], enemies[i]['y']
                if is_collision(x, y, ex, ey):
                    score += 10

                    # Increase speed
                    if abs(velocity_x) < max_speed:
                        velocity_x += speed_increment if velocity_x > 0 else -speed_increment
                    if abs(velocity_y) < max_speed:
                        velocity_y += speed_increment if velocity_y > 0 else -speed_increment

                    enemies.pop(i)
                    enemies.append({
                        'x': random.randint(0, WIDTH - alien_image.get_width()),
                        'y': random.randint(0, HEIGHT - alien_image.get_height())
                    })

            # Bullet movement
            for bullet in bullets[:]:
                bullet['y'] += BULLET_SPEED

                if is_collision(x, y, bullet['x'], bullet['y'], 30):
                    game_over = True

                if bullet['y'] > HEIGHT:
                    bullets.remove(bullet)

        # -------- DRAW --------
        window.fill(BLACK)

        for enemy in enemies:
            window.blit(alien_image, (enemy['x'], enemy['y']))

        for bullet in bullets:
            pygame.draw.circle(window, RED, (bullet['x'], bullet['y']), 5)

        window.blit(robot, (x, y))

        score_text = hud_font.render(f"Score: {score}", True, WHITE)
        window.blit(score_text, (WIDTH - 140, 10))

        speed_text = hud_font.render(f"Speed: {round(abs(velocity_x),1)}", True, WHITE)
        window.blit(speed_text, (10, 10))

        # -------- GAME OVER --------
        if game_over:
            over = title_font.render("GAME OVER", True, RED)
            final = hud_font.render(f"Final Score: {score}", True, WHITE)
            hint = hud_font.render("Press R to Restart | ESC to Menu", True, WHITE)

            window.blit(over, over.get_rect(center=(WIDTH // 2, 180)))
            window.blit(final, final.get_rect(center=(WIDTH // 2, 240)))
            window.blit(hint, hint.get_rect(center=(WIDTH // 2, 300)))

            pygame.display.flip()

            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            return game_loop()
                        if event.key == pygame.K_ESCAPE:
                            return

        pygame.display.flip()
        clock.tick(60)


# ---------------- START ----------------
main_menu()
