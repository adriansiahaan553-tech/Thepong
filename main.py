
import pygame
import random
import sys

pygame.init()

# =========================
# SCREEN
# =========================
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()

pygame.display.set_caption("THE PONG")
clock = pygame.time.Clock()

# =========================
# COLORS
# =========================
WHITE = (255, 255, 255)
BLACK = (15, 20, 35)
YELLOW = (255, 220, 40)
ORANGE = (255, 140, 20)
BLUE = (40, 150, 255)
RED = (255, 80, 80)
GREEN = (40, 200, 100)
GRAY = (90, 100, 120)

title_font = pygame.font.Font(None, 85)
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 30)

# =========================
# GAME SETTINGS
# =========================
GAME_BOTTOM = int(HEIGHT * 0.70)

PADDLE_WIDTH = max(12, WIDTH // 35)
PADDLE_HEIGHT = int(GAME_BOTTOM * 0.18)
PADDLE_SPEED = max(5, HEIGHT // 100)

DUCK_SIZE = max(28, WIDTH // 12)

left_paddle = pygame.Rect(
    25,
    GAME_BOTTOM // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

right_paddle = pygame.Rect(
    WIDTH - 25 - PADDLE_WIDTH,
    GAME_BOTTOM // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

ball = pygame.Rect(
    WIDTH // 2 - DUCK_SIZE // 2,
    GAME_BOTTOM // 2 - DUCK_SIZE // 2,
    DUCK_SIZE,
    DUCK_SIZE
)

ball_speed_x = 5.0
ball_speed_y = 4.0

left_score = 0
right_score = 0

computer_mode = True
paused = False

MENU = "menu"
MODE_SELECT = "mode"
PLAYING = "playing"

game_state = MENU

# =========================
# BUTTONS
# =========================
BUTTON_WIDTH = int(WIDTH * 0.38)
BUTTON_HEIGHT = max(55, int(HEIGHT * 0.075))

play_button = pygame.Rect(
    WIDTH // 2 - BUTTON_WIDTH // 2,
    HEIGHT // 2,
    BUTTON_WIDTH,
    BUTTON_HEIGHT
)

cpu_button = pygame.Rect(
    WIDTH // 2 - BUTTON_WIDTH // 2,
    HEIGHT // 2 - 45,
    BUTTON_WIDTH,
    BUTTON_HEIGHT
)

two_player_button = pygame.Rect(
    WIDTH // 2 - BUTTON_WIDTH // 2,
    HEIGHT // 2 + 35,
    BUTTON_WIDTH,
    BUTTON_HEIGHT
)

back_button = pygame.Rect(
    WIDTH // 2 - BUTTON_WIDTH // 2,
    HEIGHT // 2 + 120,
    BUTTON_WIDTH,
    BUTTON_HEIGHT
)

menu_button = pygame.Rect(10, 15, 75, 45)

pause_button = pygame.Rect(
    WIDTH // 2 - 45, 15, 90, 45
)

reset_button = pygame.Rect(
    WIDTH - 85, 15, 75, 45
)

CONTROL_SIZE = max(60, int(WIDTH * 0.22))
CONTROL_Y = int(HEIGHT * 0.77)

left_up = pygame.Rect(
    15, CONTROL_Y,
    CONTROL_SIZE, CONTROL_SIZE
)

left_down = pygame.Rect(
    15, CONTROL_Y + CONTROL_SIZE + 10,
    CONTROL_SIZE, CONTROL_SIZE
)

right_up = pygame.Rect(
    WIDTH - CONTROL_SIZE - 15,
    CONTROL_Y,
    CONTROL_SIZE, CONTROL_SIZE
)

right_down = pygame.Rect(
    WIDTH - CONTROL_SIZE - 15,
    CONTROL_Y + CONTROL_SIZE + 10,
    CONTROL_SIZE, CONTROL_SIZE
)

# =========================
# FUNCTIONS
# =========================
def draw_text(text, font_obj, color, center):
    image = font_obj.render(text, True, color)
    rect = image.get_rect(center=center)
    screen.blit(image, rect)


def draw_button(rect, text, color):
    pygame.draw.rect(
        screen, color, rect,
        border_radius=15
    )

    pygame.draw.rect(
        screen, WHITE, rect,
        2, border_radius=15
    )

    draw_text(
        text, small_font, WHITE,
        rect.center
    )


def reset_ball(direction=None):
    global ball_speed_x, ball_speed_y

    ball.center = (
        WIDTH // 2,
        GAME_BOTTOM // 2
    )

    if direction is None:
        direction = random.choice([-1, 1])

    ball_speed_x = 5.0 * direction
    ball_speed_y = random.choice([-4.0, -3.0, 3.0, 4.0])


def reset_game():
    global left_score, right_score, paused

    left_score = 0
    right_score = 0
    paused = False

    left_paddle.centery = GAME_BOTTOM // 2
    right_paddle.centery = GAME_BOTTOM // 2

    reset_ball()


def start_game(mode):
    global computer_mode, game_state

    computer_mode = mode
    game_state = PLAYING
    reset_game()


def draw_duck(rect):
    x, y = rect.center

    # Body
    pygame.draw.ellipse(
        screen, YELLOW,
        (
            x - DUCK_SIZE // 2,
            y - DUCK_SIZE // 3,
            DUCK_SIZE,
            DUCK_SIZE * 2 // 3
        )
    )

    # Head
    pygame.draw.circle(
        screen, YELLOW,
        (
            x + DUCK_SIZE // 4,
            y - DUCK_SIZE // 4
        ),
        DUCK_SIZE // 3
    )

    # Beak
    pygame.draw.polygon(
        screen, ORANGE,
        [
            (x + DUCK_SIZE // 2,
             y - DUCK_SIZE // 4),
            (x + DUCK_SIZE // 2 + DUCK_SIZE // 3,
             y - DUCK_SIZE // 5),
            (x + DUCK_SIZE // 2,
             y + DUCK_SIZE // 8)
        ]
    )

    # Eye
    pygame.draw.circle(
        screen, BLACK,
        (
            x + DUCK_SIZE // 4,
            y - DUCK_SIZE // 3
        ),
        max(2, DUCK_SIZE // 15)
    )

    # Tail
    pygame.draw.polygon(
        screen, YELLOW,
        [
            (x - DUCK_SIZE // 2, y),
            (x - DUCK_SIZE // 2 - DUCK_SIZE // 4,
             y - DUCK_SIZE // 4),
            (x - DUCK_SIZE // 2 - DUCK_SIZE // 4,
             y + DUCK_SIZE // 4)
        ]
    )


# =========================
# MAIN LOOP
# =========================
reset_ball()
running = True

while running:
    clock.tick(60)

    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()[0]

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE:
                if game_state == PLAYING:
                    paused = not paused

            if event.key == pygame.K_r:
                reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if game_state == MENU:
                if play_button.collidepoint(pos):
                    game_state = MODE_SELECT

            elif game_state == MODE_SELECT:
                if cpu_button.collidepoint(pos):
                    start_game(True)

                elif two_player_button.collidepoint(pos):
                    start_game(False)

                elif back_button.collidepoint(pos):
                    game_state = MENU

            elif game_state == PLAYING:
                if menu_button.collidepoint(pos):
                    game_state = MENU
                    paused = False

                elif pause_button.collidepoint(pos):
                    paused = not paused

                elif reset_button.collidepoint(pos):
                    reset_game()

    # =========================
    # UPDATE GAME
    # =========================
    if game_state == PLAYING and not paused:

        # Player 1
        if mouse_pressed and left_up.collidepoint(mouse_pos):
            left_paddle.y -= PADDLE_SPEED

        if mouse_pressed and left_down.collidepoint(mouse_pos):
            left_paddle.y += PADDLE_SPEED

        # Player 2 / Computer
        if computer_mode:
            target = ball.centery

            if right_paddle.centery < target - 10:
                right_paddle.y += PADDLE_SPEED - 2

            elif right_paddle.centery > target + 10:
                right_paddle.y -= PADDLE_SPEED - 2

        else:
            if mouse_pressed and right_up.collidepoint(mouse_pos):
                right_paddle.y -= PADDLE_SPEED

            if mouse_pressed and right_down.collidepoint(mouse_pos):
                right_paddle.y += PADDLE_SPEED

        # Keep paddles inside game area
        game_area = pygame.Rect(
            0, 0, WIDTH, GAME_BOTTOM
        )

        left_paddle.clamp_ip(game_area)
        right_paddle.clamp_ip(game_area)

        # Move ball
        ball.x += int(ball_speed_x)
        ball.y += int(ball_speed_y)

        # Wall bounce
        if ball.top <= 0:
            ball.top = 0
            ball_speed_y = abs(ball_speed_y)

        if ball.bottom >= GAME_BOTTOM:
            ball.bottom = GAME_BOTTOM
            ball_speed_y = -abs(ball_speed_y)

        # Left paddle bounce
        if ball.colliderect(left_paddle) and ball_speed_x < 0:
            ball.left = left_paddle.right

            ball_speed_x = abs(ball_speed_x) * 1.08
            ball_speed_y *= 1.05

        # Right paddle bounce
        if ball.colliderect(right_paddle) and ball_speed_x > 0:
            ball.right = right_paddle.left

            ball_speed_x = -abs(ball_speed_x) * 1.08
            ball_speed_y *= 1.05

        # Speed limit
        MAX_SPEED = 16

        ball_speed_x = max(
            -MAX_SPEED,
            min(MAX_SPEED, ball_speed_x)
        )

        ball_speed_y = max(
            -MAX_SPEED,
            min(MAX_SPEED, ball_speed_y)
        )

        # Score
        if ball.right < 0:
            right_score += 1
            reset_ball(1)

        if ball.left > WIDTH:
            left_score += 1
            reset_ball(-1)

    # =========================
    # DRAW
    # =========================
    screen.fill(BLACK)

    if game_state == MENU:

        draw_text(
            "THE PONG",
            title_font,
            YELLOW,
            (WIDTH // 2, HEIGHT // 3)
        )

        draw_text(
            "DUCK EDITION",
            small_font,
            WHITE,
            (WIDTH // 2, HEIGHT // 3 + 65)
        )

        draw_duck(
            pygame.Rect(
                WIDTH // 2 - DUCK_SIZE // 2,
                HEIGHT // 2 - 110,
                DUCK_SIZE,
                DUCK_SIZE
            )
        )

        draw_button(play_button, "PLAY", GREEN)

    elif game_state == MODE_SELECT:

        draw_text(
            "SELECT MODE",
            font,
            YELLOW,
            (WIDTH // 2, HEIGHT // 3)
        )

        draw_button(cpu_button, "VS COMPUTER", BLUE)
        draw_button(two_player_button, "2 PLAYERS", RED)
        draw_button(back_button, "BACK", GRAY)

    elif game_state == PLAYING:

        pygame.draw.line(
            screen, GRAY,
            (WIDTH // 2, 0),
            (WIDTH // 2, GAME_BOTTOM),
            3
        )

        pygame.draw.rect(screen, BLUE, left_paddle)
        pygame.draw.rect(screen, RED, right_paddle)

        draw_duck(ball)

        draw_text(
            str(left_score),
            font,
            WHITE,
            (WIDTH // 2 - 65, 85)
        )

        draw_text(
            str(right_score),
            font,
            WHITE,
            (WIDTH // 2 + 65, 85)
        )

        draw_button(menu_button, "MENU", GRAY)
        draw_button(pause_button, "PAUSE", GREEN)
        draw_button(reset_button, "RESET", RED)

        draw_button(left_up, "UP", BLUE)
        draw_button(left_down, "DOWN", BLUE)

        if not computer_mode:
            draw_button(right_up, "UP", RED)
            draw_button(right_down, "DOWN", RED)

        if paused:
            draw_text(
                "PAUSED",
                font,
                YELLOW,
                (WIDTH // 2, GAME_BOTTOM // 2)
            )

    pygame.display.flip()

pygame.quit()
sys.exit()
