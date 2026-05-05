import pygame
import random


# 1. 基本設定
pygame.init()
WIDTH, HEIGHT = 400, 400
GRID = 20
ROWS = WIDTH // GRID
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)


# 2. 遊戲初始化
snake = [(5, 5), (4, 5), (3, 5)]
direction = (1, 0)
food = (10, 10)
score = 0
game_over = False


def new_food():
    while True:
        pos = (random.randint(0, ROWS - 1), random.randint(0, ROWS - 1))
        if pos not in snake:
            return pos


# 3. 更新遊戲
def update_game():
    global snake, food, score, game_over

    if game_over:
        return

    head_x, head_y = snake[0]
    dx, dy = direction
    new_head = (head_x + dx, head_y + dy)

    # 撞牆或撞到自己
    if (
        new_head[0] < 0 or new_head[0] >= ROWS or
        new_head[1] < 0 or new_head[1] >= ROWS or
        new_head in snake
    ):
        game_over = True
        return

    snake.insert(0, new_head)

    if new_head == food:
        score += 1
        food = new_food()
    else:
        snake.pop()


# 4. 畫面顯示
def draw_game():
    screen.fill((240, 240, 240))

    for x, y in snake:
        pygame.draw.rect(screen, (0, 180, 0), (x * GRID, y * GRID, GRID, GRID))

    fx, fy = food
    pygame.draw.rect(screen, (220, 50, 50), (fx * GRID, fy * GRID, GRID, GRID))

    text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(text, (10, 10))

    if game_over:
        over = font.render("Game Over", True, (0, 0, 0))
        screen.blit(over, (130, 180))


# 5. 主程式迴圈
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    update_game()
    draw_game()
    pygame.display.update()
    clock.tick(8)

pygame.quit()
