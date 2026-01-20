import pygame
import random
import math

# Initialize pygame
pygame.init()

# Window setup
WIDTH, HEIGHT = 640, 480
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Robot vs Aliens")

# Load images
robot = pygame.image.load("robot.png")
alien_image = pygame.image.load("alien.png")

# Robot initial position and movement
x = random.randint(0, WIDTH - robot.get_width())
y = random.randint(0, HEIGHT - robot.get_height())
velocity_x = 1
velocity_y = 1

# Score
count = 0

# Font for score
font = pygame.font.Font(None, 36)

# Clock
clock = pygame.time.Clock()

# Enemies setup
num_enemies = random.randint(5, 10)
enemies = [alien_image for _ in range(num_enemies)]
enemies_info = [
    {
        'x': random.randint(0, WIDTH - alien_image.get_width()),
        'y': random.randint(0, HEIGHT - alien_image.get_height())
    }
    for _ in range(num_enemies)
]

# Collision detection
def is_collision(x, y, enemy_x, enemy_y, threshold=50):
    distance = math.sqrt((x - enemy_x) ** 2 + (y - enemy_y) ** 2)
    return distance < threshold

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print(f"Final Score: {count}")
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and x > 0:
                x -= 10
            if event.key == pygame.K_RIGHT and x < WIDTH - robot.get_width():
                x += 10

    # Clear screen
    window.fill((0, 0, 0))

    # Draw robot
    window.blit(robot, (x, y))

    # Draw enemies and check collision
    for i in range(len(enemies_info) - 1, -1, -1):
        enemy_x = enemies_info[i]['x']
        enemy_y = enemies_info[i]['y']

        window.blit(enemies[i], (enemy_x, enemy_y))

        if is_collision(x, y, enemy_x, enemy_y):
            count += 10
            enemies_info.pop(i)
            enemies.pop(i)

            enemies_info.append({
                'x': random.randint(0, WIDTH - alien_image.get_width()),
                'y': random.randint(0, HEIGHT - alien_image.get_height())
            })
            enemies.append(alien_image)

    # Draw score (Top Right)
    score_text = font.render(f"Score: {count}", True, (255, 255, 255))
    score_rect = score_text.get_rect(topright=(WIDTH - 10, 10))
    window.blit(score_text, score_rect)

    # Robot movement
    x += velocity_x
    y += velocity_y

    # Boundary collision
    if x <= 0 or x + robot.get_width() >= WIDTH:
        velocity_x *= -1
    if y <= 0 or y + robot.get_height() >= HEIGHT:
        velocity_y *= -1

    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
