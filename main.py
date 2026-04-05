import pygame
import random

# constants for the window width and height values
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720

# the RGB values for the colors used in the game
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)

def main():
    # GAME SETUP

    # initialize the PyGame library (this is absolutely necessary)
    pygame.init()

    # this creates the window for the game
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # set the window's title
    pygame.display.set_caption("Pong")

    # these are the players' game paddles
    # pygame.Rect needs x, y, width and height
    paddle_1_rect = pygame.Rect(30, SCREEN_HEIGHT // 2 - 50, 7, 100)
    paddle_2_rect = pygame.Rect(SCREEN_WIDTH - 50, SCREEN_HEIGHT // 2 - 50, 7, 100)

    # track by how much the players' paddles will move per frame
    paddle_1_move = 0
    paddle_2_move = 0

    # this is the rectangle that represents the ball
    ball_rect = pygame.Rect(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 25, 25)

    # determine the x and y speed of the ball
    ball_accel_x = random.randint(2, 4)
    ball_accel_y = random.randint(2, 4)

    # randomize the direction of the ball
    if random.randint(1, 2) == 1:
        ball_accel_x *= -1
    if random.randint(1, 2) == 1:
        ball_accel_y *= -1

    # create the clock object to keep track of time
    clock = pygame.time.Clock()

    # track whether the game has started
    started = False

    # load the Consolas font
    font = pygame.font.SysFont('Consolas', 30)

    # GAME LOOP
    while True:
        # get the time elapsed since the last frame (in ms), capped at 60 FPS
        delta_time = clock.tick(60) / 1000.0  # convert ms to seconds

        # set the background color to black (must be called every frame)
        screen.fill(COLOR_BLACK)

        # EVENT HANDLING
        for event in pygame.event.get():
            # if the user closes the window
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                # start the game on Space
                if event.key == pygame.K_SPACE and not started:
                    started = True

                # PLAYER 1 movement
                if event.key == pygame.K_w:
                    paddle_1_move = -300
                if event.key == pygame.K_s:
                    paddle_1_move = 300

                # PLAYER 2 movement
                if event.key == pygame.K_UP:
                    paddle_2_move = -300
                if event.key == pygame.K_DOWN:
                    paddle_2_move = 300

            if event.type == pygame.KEYUP:
                # stop paddle_1 when W or S is released
                if event.key in (pygame.K_w, pygame.K_s):
                    paddle_1_move = 0

                # stop paddle_2 when Up or Down is released
                if event.key in (pygame.K_UP, pygame.K_DOWN):
                    paddle_2_move = 0

        # UPDATE
        if started:
            # move the ball
            ball_rect.x += ball_accel_x * delta_time * 75
            ball_rect.y += ball_accel_y * delta_time * 75

            # bounce off the top
            if ball_rect.top < 0:
                ball_accel_y *= -1
                ball_rect.top = 0

            # bounce off the bottom
            if ball_rect.bottom > SCREEN_HEIGHT:
                ball_accel_y *= -1
                ball_rect.bottom = SCREEN_HEIGHT

            # paddle 1 collision
            if paddle_1_rect.colliderect(ball_rect) and ball_rect.left > paddle_1_rect.left:
                ball_accel_x = abs(ball_accel_x)  # always send ball to the right
                ball_rect.left = paddle_1_rect.right + 1

            # paddle 2 collision
            if paddle_2_rect.colliderect(ball_rect) and ball_rect.right < paddle_2_rect.right:
                ball_accel_x = -abs(ball_accel_x)  # always send ball to the left
                ball_rect.right = paddle_2_rect.left - 1

            # ball goes out of bounds — end the game
            if ball_rect.right < 0 or ball_rect.left > SCREEN_WIDTH:
                pygame.quit()
                return

        # move paddles
        paddle_1_rect.top += paddle_1_move * delta_time
        paddle_2_rect.top += paddle_2_move * delta_time

        # clamp paddles within the screen
        if paddle_1_rect.top < 0:
            paddle_1_rect.top = 0
        if paddle_1_rect.bottom > SCREEN_HEIGHT:
            paddle_1_rect.bottom = SCREEN_HEIGHT

        if paddle_2_rect.top < 0:
            paddle_2_rect.top = 0
        if paddle_2_rect.bottom > SCREEN_HEIGHT:
            paddle_2_rect.bottom = SCREEN_HEIGHT

        # DRAW
        pygame.draw.rect(screen, COLOR_WHITE, paddle_1_rect)
        pygame.draw.rect(screen, COLOR_WHITE, paddle_2_rect)
        pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

        # show "Press Space to Start" until the game begins
        if not started:
            text = font.render('Press Space to Start', True, COLOR_WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, text_rect)

        # update the display
        pygame.display.flip()

if __name__ == '__main__':
    main()