import pygame

pygame.init()

WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Keep It Bouncing!")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 32)

paddle = pygame.Rect(WIDTH // 2 - 60, HEIGHT - 40, 120, 15)
ball = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
velocity = pygame.Vector2(220, -280)
radius = 10

score = 0
game_over = False
running = True


def centered_text(text, y):
    """Draw a line of text in the middle of the window."""
    label = font.render(text, True, (240, 240, 240))
    screen.blit(label, label.get_rect(center=(WIDTH // 2, y)))


while running:
    # Use elapsed time so movement doesn't depend on the frame rate.
    # The cap prevents huge jumps if the window freezes briefly.
    dt = min(clock.tick(60) / 1000, 0.03)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE and game_over:
                ball.update(WIDTH // 2, HEIGHT // 2)
                velocity.update(220, -280)
                paddle.centerx = WIDTH // 2
                score = 0
                game_over = False

    if not game_over:
        keys = pygame.key.get_pressed()
        direction = keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
        paddle.x += round(direction * 450 * dt)

        # Don't let the paddle leave the window.
        paddle.clamp_ip(screen.get_rect())

        ball += velocity * dt

        # Bounce off the side walls and ceiling.
        if ball.x < radius:
            ball.x = radius
            velocity.x = abs(velocity.x)
        elif ball.x > WIDTH - radius:
            ball.x = WIDTH - radius
            velocity.x = -abs(velocity.x)

        if ball.y < radius:
            ball.y = radius
            velocity.y = abs(velocity.y)

        # A small rectangle around the ball keeps collision checks simple.
        ball_rect = pygame.Rect(
            round(ball.x) - radius,
            round(ball.y) - radius,
            radius * 2,
            radius * 2,
        )

        if velocity.y > 0 and ball_rect.colliderect(paddle):
            ball.y = paddle.top - radius
            velocity.y = -abs(velocity.y)

            # Hitting near an edge sends the ball farther sideways.
            offset = (ball.x - paddle.centerx) / (paddle.width / 2)
            velocity.x = offset * 320
            score += 1

        if ball.y - radius > HEIGHT:
            game_over = True

    # Clear the old frame before drawing the new one.
    screen.fill((25, 28, 38))
    pygame.draw.rect(screen, (90, 190, 255), paddle, border_radius=6)
    pygame.draw.circle(
        screen,
        (255, 210, 90),
        (round(ball.x), round(ball.y)),
        radius,
    )

    score_label = font.render(f"Score: {score}", True, (240, 240, 240))
    screen.blit(score_label, (15, 15))

    if game_over:
        centered_text("You missed!", HEIGHT // 2 - 20)
        centered_text("Press SPACE to play again", HEIGHT // 2 + 20)

    pygame.display.flip()

pygame.quit()