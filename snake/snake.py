import pygame
import random
import time

# Инициализация
pygame.init()

# Цвета
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
GOLD = (255, 215, 0) # Цвет для тяжелой еды

# Размеры экрана
WIDTH, HEIGHT = 600, 400
SNAKE_BLOCK = 20

# Шрифты
score_font = pygame.font.SysFont("comicsansms", 30)

def display_info(score, level, timer):
    """Отображение счета, уровня и времени до исчезновения еды"""
    val = score_font.render(f"Score: {score}  Lvl: {level}  Time: {timer}", True, YELLOW)
    return val

class Food:
    def __init__(self, snake_list):
        self.spawn(snake_list)

    def spawn(self, snake_list):
        # Случайный вес: 1 (80% шанс) или 3 (20% шанс)
        self.weight = random.choices([1, 3], weights=[80, 20])[0]
        self.color = RED if self.weight == 1 else GOLD
        
        # Таймер жизни еды (в кадрах/итерациях цикла)
        self.life_time = 100 if self.weight == 1 else 60 # Золотая еда исчезает быстрее
        
        # Генерация позиции (кратной размеру блока)
        while True:
            self.x = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 20.0) * 20.0
            self.y = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 20.0) * 20.0
            if [self.x, self.y] not in snake_list:
                break

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, [self.x, self.y, SNAKE_BLOCK, SNAKE_BLOCK])

def gameLoop():
    game_over = False
    game_close = False

    x1, y1 = WIDTH / 2, HEIGHT / 2
    x1_change, y1_change = 0, 0

    snake_list = []
    length_of_snake = 1
    score = 0
    level = 1
    speed = 10

    # Создаем первый объект еды
    food = Food(snake_list)
    
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    while not game_over:

        while game_close:
            screen.fill(BLACK)
            msg = score_font.render("Game Over! Q-Выход или C-Сначала", True, RED)
            screen.blit(msg, [WIDTH / 6, HEIGHT / 3])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q: game_over = True; game_close = False
                    if event.key == pygame.K_c: gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT: game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change, y1_change = -SNAKE_BLOCK, 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change, y1_change = SNAKE_BLOCK, 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change, x1_change = -SNAKE_BLOCK, 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change, x1_change = SNAKE_BLOCK, 0

        # Столкновение со стеной
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        screen.fill(BLACK)

        # ТАЙМЕР ЕДЫ: уменьшаем время жизни
        food.life_time -= 1
        if food.life_time <= 0:
            food.spawn(snake_list) # Еда исчезла и появилась в другом месте

        food.draw(screen)

        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        for x in snake_list[:-1]:
            if x == snake_head: game_close = True

        # Рисуем змею
        for segment in snake_list:
            pygame.draw.rect(screen, GREEN, [segment[0], segment[1], SNAKE_BLOCK, SNAKE_BLOCK])

        # Вывод интерфейса
        screen.blit(display_info(score, level, food.life_time), [10, 10])

        pygame.display.update()

        # Если змея съела еду
        if x1 == food.x and y1 == food.y:
            score += food.weight        # Добавляем вес (1 или 3)
            length_of_snake += food.weight # Змея растет на величину веса
            
            # Повышение уровня каждые 5 очков
            if score // 5 >= level:
                level += 1
                speed += 2
                
            food.spawn(snake_list) # Генерируем новую еду

        clock.tick(speed)

    pygame.quit()
    quit()

gameLoop()