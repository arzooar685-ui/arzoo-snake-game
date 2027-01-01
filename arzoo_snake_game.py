
import pygame
import random
import math

pygame.init()

# DISPLAY
WIDTH, HEIGHT = 400, 760
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ARZOO SNAKE GAME")
clock = pygame.time.Clock()

# COLOURS
BG = (8, 10, 22)
GREEN = (0, 255, 155)
WHITE = (245, 245, 255)
PURPLE = (155, 100, 255)
MUTED = (120, 135, 160)
RED = (255, 75, 105)

# SNAKE SKIN COLLECTION
SKINS = {
    "NEON GREEN": (0, 255, 155),
    "GALAXY PURPLE": (170, 100, 255),
    "ICE CYAN": (50, 200, 255),
    "ROYAL GOLD": (255, 190, 50)
}

selected_skin = "NEON GREEN"

# FONTS
title_font = pygame.font.SysFont("Arial", 32, bold=True)
font = pygame.font.SysFont("Arial", 23, bold=True)
small = pygame.font.SysFont("Arial", 16, bold=True)

# GAME VARIABLES
CELL = 20
snake = []
direction = (CELL, 0)
food = (200, 300)
score = 0
high_score = 0

particles = []

def create_particles(x, y):
    for _ in range(18):
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(1, 4)

        particles.append([
            x, y,
            math.cos(angle) * speed,
            math.sin(angle) * speed,
            25
        ])

def update_particles():
    for p in particles[:]:
        p[0] += p[2]
        p[1] += p[3]
        p[4] -= 1

        if p[4] <= 0:
            particles.remove(p)

def draw_particles():
    for p in particles:
        pygame.draw.circle(
            screen,
            GREEN,
            (int(p[0]), int(p[1])),
            max(1, p[4] // 7)
        )

game_state = "home"
move_timer = 0

# BACKGROUND STARS
stars = [
    (random.randint(0, WIDTH),
     random.randint(0, HEIGHT),
     random.randint(1, 3))
    for _ in range(45)
]


def text_center(message, fnt, color, y):
    img = fnt.render(message, True, color)
    screen.blit(img, (WIDTH // 2 - img.get_width() // 2, y))


def draw_button(rect, label, color=GREEN):
    pygame.draw.rect(screen, (22, 29, 48), rect,
                     border_radius=16)
    pygame.draw.rect(screen, color, rect, 2,
                     border_radius=16)

    img = font.render(label, True, WHITE)
    screen.blit(
        img,
        (rect.centerx - img.get_width() // 2,
         rect.centery - img.get_height() // 2)
    )


def random_food():
    while True:
        position = (
            random.randrange(1, WIDTH // CELL - 1) * CELL,
            random.randrange(5, 24) * CELL
        )
        if position not in snake:
            return position


def start_game():
    global snake, direction, food, score
    global game_state, move_timer

    snake = [(200, 300), (180, 300), (160, 300)]
    direction = (CELL, 0)
    score = 0
    food = random_food()
    move_timer = 0
    game_state = "playing"


def change_direction(new_direction):
    global direction

    if (new_direction[0] != -direction[0]
            or new_direction[1] != -direction[1]):
        direction = new_direction


def handle_touch(pos):
    global game_state

    x, y = pos

    
if game_state == "home":

    if 110 < x < 290 and 360 < y < 430:
        start_game()

    elif 110 < x < 290 and 455 < y < 515:
        game_state = "skins"

elif game_state == "skins":

    skin_names = list(SKINS.keys())

    positions = [
        (45, 330),
        (210, 330),
        (45, 425),
        (210, 425)
    ]

    for name, pos in zip(skin_names, positions):

        if (pos[0] < x < pos[0] + 145
                and pos[1] < y < pos[1] + 65):
            selected_skin = name

    if 110 < x < 290 and 550 < y < 615:
        game_state = "home"


    elif game_state == "over":
        if 110 < x < 290 and 430 < y < 495:
            start_game()
        elif 110 < x < 290 and 510 < y < 575:
            game_state = "home"

    elif game_state == "playing":
        # Pause button
        if x > 320 and y < 100:
            game_state = "paused"
            return

        # Direction buttons
        if y > 560:
            if y < 665:
                if x < 130:
                    change_direction((-CELL, 0))
                elif x > 270:
                    change_direction((CELL, 0))
                else:
                    change_direction((0, -CELL))
            elif y < 750:
                change_direction((0, CELL))

    elif game_state == "paused":
        if 100 < x < 300 and 320 < y < 400:
            game_state = "playing"
        elif 100 < x < 300 and 420 < y < 500:
            game_state = "home"


def draw_background():
    screen.fill(BG)

    for x in range(0, WIDTH, 40):
        pygame.draw.line(screen, (18, 23, 40),
                         (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, 40):
        pygame.draw.line(screen, (18, 23, 40),
                         (0, y), (WIDTH, y))

    time = pygame.time.get_ticks() / 500

    for i, (x, y, size) in enumerate(stars):
        glow = int(100 + 100 * abs(math.sin(time + i)))
        pygame.draw.circle(screen, (0, glow, 100),
                           (x, y), size)


def draw_game():
    # SCORE
    text_center("ARZOO SNAKE", title_font, GREEN, 20)
    screen.blit(small.render("SCORE: " + str(score),
                            True, WHITE), (20, 85))

    screen.blit(small.render("BEST: " + str(high_score),
                            True, PURPLE), (20, 110))

    draw_button(pygame.Rect(320, 25, 65, 55), "II", PURPLE)

    # PLAY AREA
    pygame.draw.rect(screen, (15, 21, 35),
                     (5, 145, 390, 390), 2,
                     border_radius=12)

    # FOOD ANIMATION
    pulse = abs(math.sin(pygame.time.get_ticks() / 220))
    radius = int(7 + pulse * 4)

    pygame.draw.circle(screen, (0, 90, 65),
                       (food[0] + 10, food[1] + 10),
                       radius + 7)

    pygame.draw.circle(screen, GREEN,
                       (food[0] + 10, food[1] + 10),
                       radius)
    
    # SNAKE
base_color = SKINS[selected_skin]

for i, part in enumerate(snake):

    factor = max(0.45, 1 - i * 0.015)

    color = tuple(
        int(channel * factor)
        for channel in base_color
    )

        pygame.draw.rect(
            screen, color,
            (part[0] + 2, part[1] + 2, 16, 16),
            border_radius=6
        )

    # TOUCH CONTROLS
    draw_button(pygame.Rect(150, 570, 100, 65), "UP")
    draw_button(pygame.Rect(35, 645, 100, 65), "LEFT")
    draw_button(pygame.Rect(150, 645, 100, 65), "DOWN")
    draw_button(pygame.Rect(265, 645, 100, 65), "RIGHT")

    text_center("DEVELOPED BY ARZOO KUMAR",
                small, PURPLE, 725)


def draw_home():
    draw_background()

    text_center("WELCOME TO", small, MUTED, 170)
    text_center("ARZOO", title_font, GREEN, 205)
    text_center("SNAKE GAME", title_font, WHITE, 250)

    text_center("A PREMIUM ARCADE EXPERIENCE",
                small, PURPLE, 310)

    pulse = abs(math.sin(pygame.time.get_ticks() / 400))
    button_color = (
        0, 200 + int(pulse * 55), 120
    )

    draw_button(pygame.Rect(110, 360, 180, 70),
                "PLAY NOW", button_color)
    draw_button(pygame.Rect(110, 455, 180, 60),
            "SNAKE SKINS", PURPLE)

    text_center("SMOOTH • CLASSIC • NEON",
                small, MUTED, 480)

    text_center("DEVELOPED BY",
                small, MUTED, 650)

    text_center("ARZOO KUMAR",
                font, GREEN, 680)


def draw_skins():
    draw_background()

    text_center("SKIN COLLECTION",
                title_font, GREEN, 190)

    text_center("CHOOSE YOUR SNAKE",
                small, MUTED, 245)

    skin_names = list(SKINS.keys())

    positions = [
        (45, 330),
        (210, 330),
        (45, 425),
        (210, 425)
    ]

    for name, pos in zip(skin_names, positions):

        color = SKINS[name]
        label = name

        if selected_skin == name:
            label = name + " *"

        rect = pygame.Rect(pos[0], pos[1], 145, 65)

        draw_button(rect, label, color)

    draw_button(
        pygame.Rect(110, 550, 180, 65),
        "BACK",
        PURPLE
    )

def draw_pause():
    draw_background()
    text_center("GAME PAUSED", title_font, GREEN, 210)

    draw_button(pygame.Rect(100, 320, 200, 75),
                "RESUME")
    draw_button(pygame.Rect(100, 420, 200, 75),
                "HOME", PURPLE)


def draw_game_over():
    draw_background()
    text_center("GAME OVER", title_font, RED, 280)
    text_center("YOUR SCORE: " + str(score),
                font, WHITE, 340)

    draw_button(pygame.Rect(110, 430, 180, 65),
                "PLAY AGAIN")

    draw_button(pygame.Rect(110, 510, 180, 65),
                "HOME", PURPLE)


running = True

while running:
    dt = clock.tick(60)
    move_timer += dt
    update_particles()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            handle_touch(event.pos)

        elif event.type == pygame.FINGERDOWN:
            handle_touch((
                int(event.x * WIDTH),
                int(event.y * HEIGHT)
            ))

    # KEYBOARD SUPPORT
    keys = pygame.key.get_pressed()

    if game_state == "playing":
        if keys[pygame.K_UP]:
            change_direction((0, -CELL))
        elif keys[pygame.K_DOWN]:
            change_direction((0, CELL))
        elif keys[pygame.K_LEFT]:
            change_direction((-CELL, 0))
        elif keys[pygame.K_RIGHT]:
            change_direction((CELL, 0))

    # SNAKE MOVEMENT
    if game_state == "playing" and move_timer >= 120:
        move_timer = 0

        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        collision = (
            head[0] < 0 or head[0] >= WIDTH
            or head[1] < 145 or head[1] >= 535
            or head in snake
        )

        if collision:
            high_score = max(high_score, score)
            game_state = "over"

        else:
            snake.insert(0, head)

            
            if head == food:
                score += 10
                high_score = max(high_score, score)

                create_particles(food[0] + 10, food[1] + 10)

                food = random_food()
            else:
                snake.pop()
                
    
# DRAW
if game_state == "home":
    draw_home()

elif game_state == "skins":
    draw_skins()

elif game_state == "playing":
    draw_background()
    draw_game()

elif game_state == "paused":
    draw_pause()

elif game_state == "over":
    draw_game_over()


    pygame.display.flip()

pygame.quit()
