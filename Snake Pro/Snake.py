import pygame
from random import randint
import os

pygame.init()
pygame.mixer.init()


# ================== SOUND ==================
eat_sound = pygame.mixer.Sound('bruh.mp3')
eat_sound.set_volume(0.5)

def play_eat_sound():
    eat_sound.stop()
    eat_sound.play()


# ================== SETTINGS ==================
brightness = 1.0
eat_volume = 0.5


# ================== SCREEN ==================
SIZE = 841
CELL = 30
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption('Snake Pro')


# ================== COLORS ==================
PINK = (255, 192, 203)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

font = pygame.font.SysFont(None, 40)
clock = pygame.time.Clock()


# ================== HIGH SCORE ==================
def load_high_score():
    if not os.path.exists("highscore.txt"):
        return 0
    with open("highscore.txt", "r") as f:
        return int(f.read())

def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

high_score = load_high_score()


# ================== OPTIONS MENU ==================
def show_options():
    global brightness, eat_volume

    selected = 0

    while True:
        screen.fill(BLACK)

        title = font.render("OPTIONS", True, PINK)

        bright_text = font.render(f"Brightness: {int(brightness*100)}%", True, WHITE)
        volume_text = font.render(f"Eat Sound: {int(eat_volume*100)}%", True, WHITE)
        guide = font.render("← → Adjust | ↑ ↓ Select | ESC Back", True, (180,180,180))

        if selected == 0:
            bright_text = font.render(f"> Brightness: {int(brightness*100)}%", True, PINK)
        else:
            volume_text = font.render(f"> Eat Sound: {int(eat_volume*100)}%", True, PINK)

        screen.blit(title, title.get_rect(center=(SIZE//2, SIZE//2 - 100)))
        screen.blit(bright_text, bright_text.get_rect(center=(SIZE//2, SIZE//2 - 30)))
        screen.blit(volume_text, volume_text.get_rect(center=(SIZE//2, SIZE//2 + 20)))
        screen.blit(guide, guide.get_rect(center=(SIZE//2, SIZE//2 + 100)))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

                if event.key == pygame.K_UP:
                    selected = (selected - 1) % 2
                if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % 2

                if event.key == pygame.K_LEFT:
                    if selected == 0:
                        brightness = max(0.1, brightness - 0.1)
                    else:
                        eat_volume = max(0.0, eat_volume - 0.1)
                        eat_sound.set_volume(eat_volume)

                if event.key == pygame.K_RIGHT:
                    if selected == 0:
                        brightness = min(1.0, brightness + 0.1)
                    else:
                        eat_volume = min(1.0, eat_volume + 0.1)
                        eat_sound.set_volume(eat_volume)


# ================== MENU ==================
def show_menu():
    global high_score

    while True:
        screen.fill(BLACK)

        title = font.render("SNAKE PRO", True, PINK)
        high_text = font.render(f"High Score: {high_score}", True, (255, 215, 0))
        start_text = font.render("Press ENTER to Start", True, WHITE)
        option_text = font.render("Press O for Options", True, WHITE)
        quit_text = font.render("Press ESC to Quit", True, WHITE)

        screen.blit(title, title.get_rect(center=(SIZE//2, SIZE//2 - 100)))
        screen.blit(high_text, high_text.get_rect(center=(SIZE//2, SIZE//2 - 50)))
        screen.blit(start_text, start_text.get_rect(center=(SIZE//2, SIZE//2)))
        screen.blit(option_text, option_text.get_rect(center=(SIZE//2, SIZE//2 + 50)))
        screen.blit(quit_text, quit_text.get_rect(center=(SIZE//2, SIZE//2 + 100)))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()
                if event.key == pygame.K_o:
                    show_options()


# ================== GAME ==================
def random_apple(snakes):
    GRID = SIZE // CELL
    while True:
        apple = [randint(0, GRID-1), randint(0, GRID-1)]
        if apple not in snakes:
            return apple

def new_game():
    snakes = [[5, 6], [5, 7], [5, 8]]
    direction = "right"
    apple = random_apple(snakes)
    score = 0
    speed = 8.5
    return snakes, direction, apple, score, speed


#================== START ==================
show_menu()

snakes, direction, apple, score, speed = new_game()

running = True
game_over = False

while running:
    clock.tick(speed)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_UP and direction != "down":
                    direction = "up"
                if event.key == pygame.K_DOWN and direction != "up":
                    direction = "down"
                if event.key == pygame.K_LEFT and direction != "right":
                    direction = "left"
                if event.key == pygame.K_RIGHT and direction != "left":
                    direction = "right"
            else:
                show_menu()
                snakes, direction, apple, score, speed = new_game()
                game_over = False

    if not game_over:
        head = snakes[-1].copy()

        if direction == "right":
            head[0] += 1
        elif direction == "left":
            head[0] -= 1
        elif direction == "up":
            head[1] -= 1
        elif direction == "down":
            head[1] += 1

        GRID = SIZE // CELL

        if head[0] < 0 or head[0] >= GRID or head[1] < 0 or head[1] >= GRID or head in snakes:
            game_over = True
            if score > high_score:
                high_score = score
                save_high_score(high_score)
        else:
            snakes.append(head)

            if head == apple:
                apple = random_apple(snakes)
                score += 1
                speed = min(speed + 0.5, 20)
                play_eat_sound()
            else:
                snakes.pop(0)

    # DRAW
    screen.fill(BLACK)

    for i in range(37):
        pygame.draw.line(screen, WHITE, (0, i * CELL), (SIZE, i * CELL))
        pygame.draw.line(screen, WHITE, (i * CELL, 0), (i * CELL, SIZE))

    for s in snakes:
        pygame.draw.rect(screen, PINK, (s[0] * CELL, s[1] * CELL, CELL, CELL))

    pygame.draw.rect(screen, RED, (apple[0]*CELL, apple[1]*CELL, CELL, CELL))

    score_text = font.render(f"Score: {score}", True, WHITE)
    high_text = font.render(f"High: {high_score}", True, (255, 215, 0))

    screen.blit(score_text, (10, 10))
    screen.blit(high_text, (10, 40))

    if game_over:
        over_text = font.render("GAME OVER", True, RED)
        replay_text = font.render("Press any key", True, WHITE)

        screen.blit(over_text, over_text.get_rect(center=(SIZE//2, SIZE//2 - 20)))
        screen.blit(replay_text, replay_text.get_rect(center=(SIZE//2, SIZE//2 + 20)))

    # APPLY BRIGHTNESS
    if brightness < 1.0:
        dark_surface = pygame.Surface((SIZE, SIZE))
        dark_surface.set_alpha(int((1 - brightness) * 255))
        dark_surface.fill((0, 0, 0))
        screen.blit(dark_surface, (0, 0))

    pygame.display.flip()

pygame.quit()