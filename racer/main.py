import pygame, sys
from pygame.locals import *
import random, time

# Инициализация
pygame.init()

FPS = 60
FramePerSec = pygame.time.Clock()

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
YELLOW = (255, 255, 0)
GOLD = (255, 215, 0)

# Настройки экрана
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5        # Начальная скорость врага
SCORE = 0        # Очки за пройденные машины
COIN_COUNT = 0   # Общий счет собранных монет (вес)
N = 10           # Каждые N монет враг будет ускоряться

# Шрифты
font_small = pygame.font.SysFont("Verdana", 20)
font_big = pygame.font.SysFont("Verdana", 60)
game_over_txt = font_big.render("Game Over", True, BLACK)

# Загрузка фона
try:
    background = pygame.image.load("racer/AnimatedStreet.png")
except:
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.fill(WHITE)

DISPLAYSURF = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Racer: Coin Weights & Speed Boost")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("racer/Enemy.png")
        self.image = pygame.transform.scale(self.image, (40, 80))
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), -100) 

    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            SCORE += 1 
            self.rect.top = -100
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), -100)

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.load_coin()
        
    def load_coin(self):
        # Случайно выбираем "вес" монеты: 1 (обычная) или 5 (редкая/тяжелая)
        self.weight = random.choices([1, 5], weights=[80, 20])[0]
        
        try:
            self.image = pygame.image.load("racer/Coin.png")
            # Если монета тяжелая (5), делаем её визуально больше
            size = 45 if self.weight == 5 else 30
            self.image = pygame.transform.scale(self.image, (size, size))
        except:
            # Запасной вариант, если нет картинки
            size = 40 if self.weight == 5 else 20
            self.image = pygame.Surface((size, size))
            self.image.set_colorkey(BLACK)
            color = GOLD if self.weight == 5 else YELLOW
            pygame.draw.circle(self.image, color, (size//2, size//2), size//2)

        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), -100)

    def move(self):
        self.rect.move_ip(0, 5) # Монеты падают с постоянной скоростью
        if (self.rect.top > 600):
            self.reset()

    def reset(self):
        self.load_coin() # При сбросе генерируем новый вес и размер
        self.rect.top = -100
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), -100)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("racer/Player.png")
        self.image = pygame.transform.scale(self.image, (40, 80))
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
        
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0:
            if pressed_keys[K_LEFT]:
                self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH:        
            if pressed_keys[K_RIGHT]:
                self.rect.move_ip(5, 0)

# Объекты и группы
P1 = Player()
E1 = Enemy()
C1 = Coin()

enemies = pygame.sprite.Group()
enemies.add(E1)
coins = pygame.sprite.Group()
coins.add(C1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1, E1, C1)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    DISPLAYSURF.blit(background, (0,0))
    
    # Отрисовка текста (Счет машин и Вес монет)
    scores = font_small.render("Cars: " + str(SCORE), True, BLACK)
    coins_txt = font_small.render("Wealth: " + str(COIN_COUNT), True, BLACK)
    speed_txt = font_small.render("Enemy Speed: " + str(round(SPEED, 1)), True, RED)
    
    DISPLAYSURF.blit(scores, (10, 10))
    DISPLAYSURF.blit(coins_txt, (SCREEN_WIDTH - 130, 10))
    DISPLAYSURF.blit(speed_txt, (10, 35))

    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        entity.move()

    # ЛОГИКА СБОРА МОНЕТ
    coin_hit = pygame.sprite.spritecollideany(P1, coins)
    if coin_hit:
        old_total = COIN_COUNT
        COIN_COUNT += coin_hit.weight # Добавляем вес монеты (1 или 5)
        
        # УСКОРЕНИЕ ВРАГА: Если перешагнули порог каждых N монет
        if (COIN_COUNT // N) > (old_total // N):
            SPEED += 1.0 # Увеличиваем скорость врага
            
        coin_hit.reset()

    # Столкновение с врагом
    if pygame.sprite.spritecollideany(P1, enemies):
        try: pygame.mixer.Sound('racer/crash.wav').play()
        except: pass
        time.sleep(0.5)
        DISPLAYSURF.fill(RED)
        DISPLAYSURF.blit(game_over_txt, (30, 250))
        pygame.display.update()
        time.sleep(2)
        pygame.quit()
        sys.exit()        
         
    pygame.display.update()
    FramePerSec.tick(FPS)