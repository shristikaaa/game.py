import pygame

pygame.init()

# screen
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("game")

# clock
clock = pygame.time.Clock()
FPS = 60

# colours
WHITE = (255,255,255)
BLUE = (0,0,255)
RED = (255,0,0)
BLACK = (0,0,0)

# font
font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 50)

# player
player_x, player_y = 400, 300
player_speed = 5
player_size = 50

# enemy
enemy_x, enemy_y = 100, 100
enemy_speed = 2
enemy_size = 50

# time & score (NO get_ticks)
frame_count = 0
high_score = 0
game_over = False

# game loop
running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # restart system
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player_x, player_y = 400, 300
                enemy_x, enemy_y = 100, 100
                frame_count = 0
                game_over = False

    screen.fill(WHITE)

    if not game_over:
        frame_count += 1   # each frame count

        # simulate keyboard input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        if keys[pygame.K_UP]:
            player_y -= player_speed
        if keys[pygame.K_DOWN]:
            player_y += player_speed

        # boundary check
        if player_x < 0:
            player_x = 0
        if player_x > 800 - player_size:
            player_x = 800 - player_size
        if player_y < 0:
            player_y = 0
        if player_y > 600 - player_size:
            player_y = 600 - player_size

        # enemy chasing logic
        if enemy_x < player_x:
            enemy_x += enemy_speed
        if enemy_x > player_x:
            enemy_x -= enemy_speed
        if enemy_y < player_y:
            enemy_y += enemy_speed
        if enemy_y > player_y:
            enemy_y -= enemy_speed

        # draw rectangles
        player = pygame.Rect(player_x, player_y, player_size, player_size)
        enemy = pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size)

        pygame.draw.rect(screen, BLUE, player)
        pygame.draw.rect(screen, RED, enemy)

        # time calculation using frame count
        total_seconds = frame_count // FPS
        minutes = total_seconds // 60
        seconds = total_seconds % 60

        # blit time and high score
        time_text = font.render(
            "Time: " + str(minutes) + "m " + str(seconds) + "s", True, BLACK)
        high_text = font.render(
            "High Score: " + str(high_score) + "s", True, BLACK)

        screen.blit(time_text, (10,10))
        screen.blit(high_text, (10,40))

        # collision detection
        if player.colliderect(enemy):
            game_over = True
            if total_seconds > high_score:
                high_score = total_seconds

    else:
        # game over screen
        over_text = big_font.render("GAME OVER", True, RED)
        info_text = font.render("Press R to Restart", True, BLACK)

        screen.blit(over_text, (280,250))
        screen.blit(info_text, (300,310))

    # update the screen
    pygame.display.update()

pygame.quit()
