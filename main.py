import pygame

pygame.init()
frame_size_x = 688
frame_size_y = 300
window_screen = pygame.display.set_mode((frame_size_x, frame_size_y))
pygame.display.set_caption("City Dog")
Clock = pygame.time.Clock()
FPS = 60

start_time = 0

game_active = False

# font
font = pygame.font.Font('gallery/sprites/fonts/Pixeltype.ttf', 32)

# bg
ground = pygame.image.load('gallery/sprites/bg/cyberpunk/assets/version2/layers/foreground.png').convert_alpha()
bg_1 = pygame.image.load('gallery/sprites/bg/cyberpunk/assets/version2/layers/middle.png').convert_alpha()
bg_2 = pygame.image.load('gallery/sprites/bg/cyberpunk/assets/version2/layers/back.png').convert()

bg2newscale = pygame.transform.scale(bg_2, (frame_size_x, frame_size_y))

# player
player_walk_sprite = pygame.image.load('gallery/sprites/animal/doggie/walk.png').convert_alpha()
player_walk_num_frames = 6
frame_width_walk = player_walk_sprite.get_width() // player_walk_num_frames
player_dead_sprite = pygame.image.load('gallery/sprites/animal/doggie/death.png').convert_alpha()
player_dead_num_frames = 4
frame_width_dead = player_dead_sprite.get_width() // player_dead_num_frames


# car
car_sprite = pygame.image.load('gallery/sprites/car/sportscar.png').convert_alpha()

def extract_frames(sprite_sheet, num_frames, frame_width):
    frames = []
    for i in range(num_frames):
        frame = sprite_sheet.subsurface((i * frame_width, 0, frame_width, sprite_sheet.get_height()))
        frames.append(frame.copy())
    return frames

player_walk_frames = extract_frames(player_walk_sprite, player_walk_num_frames, frame_width_walk)
player_dead_frames = extract_frames(player_dead_sprite, player_dead_num_frames,  frame_width_dead)
player_walk_frame_index = 0
player_walk_animation_speed = 0.3



def animate_player(screen, frames, frame_index, animation_speed, pos, dead_image=None, dead=False):
    if dead and dead_image:
        screen.blit(dead_image, pos)
        return frame_index
    frame_index += animation_speed
    if frame_index >= len(frames):
        frame_index = 0
    screen.blit(frames[int(frame_index)], pos)
    return frame_index

# def active_game():
    global player_frame_index
    bg2newscale = pygame.transform.scale(bg_2, (frame_size_x, frame_size_y))
    window_screen.blit(bg2newscale, (0, 0))
    bg1newscale = pygame.transform.scale(bg_1, (frame_size_x, frame_size_y))
    window_screen.blit(bg1newscale, (0, 40))
    window_screen.blit(ground, (0, 30))
    player_pos = (50, 235)
    carnewscale = pygame.transform.scale(car_sprite, (200, 200))
    window_screen.blit(carnewscale, (350, 160))
    player_frame_index = animate_player(
        window_screen,
        player_walk_frames,
        player_walk_frame_index,
        player_walk_animation_speed,
        player_pos,
        dead_image=player_dead_frames[0],
        dead=False
    )

def inactive_game():
    window_screen.fill((227,148,45))
    game_name = font.render("City Dog", False, "white")
    game_name = pygame.transform.scale2x(game_name)
    game_name_rect = game_name.get_rect(center = ())
    game_message = font.render("Press space to start", False, "white")
    game_message_rect = game_message.get_rect(center = ())
    window_screen.blit(game_name, game_name_rect)
    window_screen.blit(game_message, game_message_rect)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            exit()
    # active_game()
    inactive_game()
    pygame.display.update()
    Clock.tick(FPS)

