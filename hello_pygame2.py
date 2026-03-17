import pygame
import sys
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Dodge & Eat Game")

WHITE = (255, 255, 255)
BLUE  = (0, 0, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)

clock = pygame.time.Clock()
running = True
game_over = False

# 플레이어
x, y = 400, 300
speed = 5
radius = 20

font = pygame.font.SysFont(None, 30)

# 점수
score = 0

# 장애물
obstacles = []

def create_obstacle():
    w = random.randint(30, 80)
    h = random.randint(30, 80)
    ox = random.randint(0, 800 - w)
    oy = -h
    spd = random.randint(4, 10)
    return [ox, oy, w, h, spd]

for _ in range(5):
    obstacles.append(create_obstacle())

# 먹이
foods = []

def create_food():
    fx = random.randint(20, 780)
    fy = -20
    fr = random.randint(10, 20)
    spd = random.randint(2, 6)
    color = (
        random.randint(50,255),
        random.randint(50,255),
        random.randint(50,255)
    )
    return [fx, fy, fr, spd, color]

for _ in range(5):
    foods.append(create_food())

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 🔥 게임오버 상태에서 Space 누르면 종료
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                running = False

    keys = pygame.key.get_pressed()
    
    dx, dy = 0, 0
    
    if keys[pygame.K_LEFT]:
        dx -= speed
    if keys[pygame.K_RIGHT]:
        dx += speed
    if keys[pygame.K_UP]:
        dy -= speed
    if keys[pygame.K_DOWN]:
        dy += speed

    # 🔥 게임 중일 때만 움직임
    if not game_over:
        x += dx
        y += dy

        # 화면 제한
        if x < radius:
            x = radius
        if x > 800 - radius:
            x = 800 - radius
        if y < radius:
            y = radius
        if y > 600 - radius:
            y = 600 - radius

        # 장애물 이동
        for obs in obstacles:
            obs[1] += obs[4]
            if obs[1] > 600:
                obs[:] = create_obstacle()

        # 먹이 이동
        for food in foods:
            food[1] += food[3]
            if food[1] > 600:
                food[:] = create_food()

        # 충돌 체크 (장애물)
        player_rect = pygame.Rect(x - radius, y - radius, radius*2, radius*2)
        for obs in obstacles:
            rect = pygame.Rect(obs[0], obs[1], obs[2], obs[3])
            if player_rect.colliderect(rect):
                game_over = True

        # 먹이 충돌
        for food in foods:
            dist = ((x - food[0])**2 + (y - food[1])**2) ** 0.5
            if dist < radius + food[2]:
                score += 1
                food[:] = create_food()

    screen.fill(WHITE)

    # 플레이어
    pygame.draw.circle(screen, BLUE, (int(x), int(y)), radius)

    # 장애물
    for obs in obstacles:
        pygame.draw.rect(screen, RED, (obs[0], obs[1], obs[2], obs[3]))

    # 먹이
    for food in foods:
        pygame.draw.circle(screen, food[4], (int(food[0]), int(food[1])), food[2])

    # 텍스트
    x_text = font.render(f"X: {int(x)}", True, BLACK)
    y_text = font.render(f"Y: {int(y)}", True, BLACK)
    score_text = font.render(f"Score: {score}", True, BLACK)

    screen.blit(x_text, (10, 10))
    screen.blit(y_text, (10, 40))
    screen.blit(score_text, (10, 70))

    # 🔥 게임오버 화면
    if game_over:
        big_font = pygame.font.SysFont(None, 80)
        text = big_font.render("GAME OVER", True, RED)
        screen.blit(text, (250, 250))

        small = font.render("Press SPACE to quit", True, BLACK)
        screen.blit(small, (270, 330))

    pygame.display.flip()

pygame.quit()
sys.exit()