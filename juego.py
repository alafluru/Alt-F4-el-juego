# pgzero

# IMPORTACION DE MODULOS
import random

# ESENCIALES
TITLE = "Alt+F4: el juego"

WIDTH = 1280
HEIGHT = 720

FPS = 30

# FONDOS Y MAS
background_1 = Actor("background_1")
background_1.topleft = (0, 0)

# COSAS PARA EL MENU
title = Actor("title_1")
title.center = (WIDTH // 2, 200)

play_button = Actor("play_button")
play_button.center = (WIDTH // 2, 400)
quit_button = Actor("quit_button")
quit_button.center = (WIDTH // 2, 500)

# BOTONES DE SELECCION DE NIVEL Y NAVEGACION
level_1_button = Actor("level_1_button")
level_1_button.center = (426, 360)

level_2_button = Actor("level_2_button")
level_2_button.center = (853, 360)

menu_button = Actor("menu_button")
menu_button.center = (1220, 60)

reset_button = Actor("reset_button")
reset_button.center = (WIDTH // 2, 450)

# PERSONAJES
player = Actor("stand", (0, 200))
player.left = 0

# OBJETOS
door = Actor("door")

# PLATAFORMAS
# NIVEL 1
platform_1 = Actor("platform_1")
platform_1.bottomleft = (0, HEIGHT)
platform_2 = Actor("platform_2")
platform_2.bottomleft = (platform_1.right, HEIGHT)
platform_3 = Actor("platform_3")
platform_3.bottomleft = (platform_2.right, HEIGHT)

platforms_lvl_1 = [platform_1, platform_2, platform_3]

# NIVEL 2
platform_4 = Actor("platform_4")
platform_4.bottomleft = (0, HEIGHT)
platform_5 = Actor("platform_5")
platform_5.bottomleft = (platform_4.right, HEIGHT)
platform_6 = Actor("platform_6")
platform_6.bottomleft = (platform_5.right, HEIGHT)
cube_1 = Actor("platform_7")
cube_1.topleft = (426, platform_6.top)
cube_2 = Actor("platform_8")
cube_2.topleft = (668, platform_6.top)

platforms_lvl_2 = [platform_4, platform_5, platform_6]
cubes_lvl_2 = [cube_1, cube_2]

# VARIABLES
mode = "menu"
speed = 6
walk_frames = ["run_1", "run_2"]
current_walk_frame = 0
frame_delay = 0
jumping = False
speed_y = 0
gravity = 1
door.x = 1200
door.bottom = platform_3.top
playing = True
falling = True
dead = False
death_frames = ["death_1", "death_2", "death_3"]
current_death_frame = 0
death_delay = 0
plat_2_moved = False
plat_5_moved = False
cube_1_moved = False
cube_2_moved = False
level_1_prepared = False
level_2_prepared = False
last_mode = None

menu_frames = ["title_1", "title_2"]
current_menu_frame = 0
menu_frame_delay = 0

# FUNCIONES
def draw():
    background_1.draw()
    if mode == "menu":
        title.draw()
        play_button.draw()
        quit_button.draw()

    elif mode == "pause":
        menu_button.draw()
        reset_button.draw()
        screen.draw.text("PAUSE", center=(WIDTH // 2, 200), fontsize=120, color="black")

    elif mode == "level_select":
        level_1_button.draw()
        level_2_button.draw()
        menu_button.draw()

    elif mode == "level_not_passed":
        menu_button.draw()
        reset_button.draw()
        screen.draw.text("TRY AGAIN", center=(WIDTH // 2, 200), fontsize=120, color="black")

    elif mode == "level_passed":
        menu_button.draw()
        reset_button.draw()
        screen.draw.text("WELL DONE", center=(WIDTH // 2, 200), fontsize=120, color="black")

    elif mode == "level_1":
        door.draw()
        player.draw()

        for platform in platforms_lvl_1:
            platform.draw()

    elif mode == "level_2":
        door.draw()
        player.draw()

        for platform in platforms_lvl_2:
            platform.draw()

        for cube in cubes_lvl_2:
            cube.draw()

def player_movement():
    global current_walk_frame, frame_delay, jumping, speed_y, playing, dead

    if not playing or dead:
        return

    moving = False

    active_obstacles = []

    if mode == "level_1":
        active_obstacles = platforms_lvl_1

    elif mode == "level_2":
        active_obstacles = platforms_lvl_2 + cubes_lvl_2

    pos_anterior_x = player.x

    if (keyboard.d or keyboard.right) and player.right <= WIDTH:
        player.x += speed
        moving = True

    elif (keyboard.a or keyboard.left) and player.left >= 0:
        player.x -= speed
        moving = True

    for obstacle in active_obstacles:
        if player.colliderect(obstacle):
            if player.x > pos_anterior_x:
                player.right = obstacle.left

            elif player.x < pos_anterior_x:
                player.left = obstacle.right

    speed_y += gravity
    player.y += speed_y

    on_ground = False

    for obstacle in active_obstacles:
        if player.colliderect(obstacle):
            if speed_y > 0:
                player.bottom = obstacle.top
                jumping = False
                speed_y = 0
                on_ground = True

            elif speed_y < 0:
                player.top = obstacle.bottom
                speed_y = 0

    # PISO DE LA PANTALLA
    if player.bottom >= HEIGHT:
        player.bottom = HEIGHT
        speed_y = 0
        jumping = False
        on_ground = True

    if not on_ground:
        jumping = True

    for obstacle in active_obstacles:
        if player.colliderect(obstacle):
            if player.centerx > obstacle.centerx:
                player.left = obstacle.right
            else:
                player.right = obstacle.left

    # CONTROL DE ANIMACION Y SALTO
    if jumping:
        player.image = "jump"
    elif moving:
        frame_delay += 1
        if frame_delay >= 8:
            current_walk_frame = (current_walk_frame + 1) % len(walk_frames)
            player.image = walk_frames[current_walk_frame]
            frame_delay = 0

    else:
        player.image = "stand"
        current_walk_frame = 0
        frame_delay = 0

def update_death_animation():
    global current_death_frame, death_delay

    if dead:
        if current_death_frame < len(death_frames) - 1:
            death_delay += 1
            if death_delay >= 8:
                current_death_frame += 1
                player.image = death_frames[current_death_frame]
                death_delay = 0

def level_1():
    global plat_2_moved, level_1_prepared, level_2_prepared, playing, dead, speed_y

    if not level_1_prepared:
        level_1_prepared = True
        level_2_prepared = False
        playing = True
        dead = False

        player.left = 0
        player.y = 200
        player.image = "stand"
        speed_y = 0
        door.x = 1200
        door.bottom = platform_3.top
        plat_2_moved = False

        platform_1.bottomleft = (0, HEIGHT)
        platform_2.bottomleft = (platform_1.right, HEIGHT)
        platform_3.bottomleft = (platform_2.right, HEIGHT)

        for platform_i in platforms_lvl_2:
            platform_i.x = 2000

    if mode != "level_1":
        return

    elif mode == "level_1":
        if player.x >= 860 and player.x <= 870 and not plat_2_moved:
            plat_2_moved = True
            animate(platform_2, tween="linear", duration=0.3, pos=(1100, platform_2.y))

def level_2():
    global plat_5_moved, cube_1_moved, cube_2_moved, dead, level_2_prepared, level_1_prepared, playing, speed_y

    if not level_2_prepared:
        level_2_prepared = True
        level_1_prepared = False
        playing = True
        dead = False

        player.left = 0
        player.y = 200
        player.image = "stand"
        speed_y = 0
        door.x = 1200
        door.bottom = platform_6.top
        plat_5_moved = False
        cube_1_moved = False
        cube_2_moved = False

        platform_4.bottomleft = (0, HEIGHT)
        platform_5.bottomleft = (platform_4.right, HEIGHT)
        platform_6.bottomleft = (platform_5.right, HEIGHT)
        cube_1.topleft = (426, platform_6.top)
        cube_2.topleft = (668, platform_6.top)

        for platform_j in platforms_lvl_1:
            platform_j.x = 2000

    if mode != "level_2":
        return

    elif mode == "level_2":
        if player.colliderect(door):
            animate(door, tween="linear", duration=0.5, pos=(door.x, (platform_6.top+160)))
            player.x = 3000
            player.y = -3000
            playing = False
            clock.schedule_unique(end_level, 2)

        if player.bottom >= HEIGHT and not dead:
            dead = True
            playing = False
            player.image = death_frames[0]
            clock.schedule_unique(end_level, 2)

        if player.x >= 132 and player.x <= 142 and not plat_5_moved:
            plat_5_moved = True
            animate(platform_5, tween="linear", duration=0.3, pos=(0, platform_5.y))

        if player.x >= 416 and player.x <= 426 and not cube_1_moved:
            cube_1_moved = True

            def move_left_cube_1_2():
                animate(cube_1, tween="linear", duration=0.3, pos=(cube_1.x, 516))

            def move_left_cube_1_1():
                animate(cube_1, tween="linear", duration=0.3, pos=(334, cube_1.y), on_finished=move_left_cube_1_2)

            animate(cube_1, tween="linear", duration=0.1, pos=(cube_1.x, 416), on_finished=move_left_cube_1_1)

        if player.x >= 658 and player.x <= 668 and not cube_2_moved:
            cube_2_moved = True

            def move_left_cube_2_2():
                animate(cube_2, tween="linear", duration=0.3, pos=(cube_2.x, 516))

            def move_left_cube_2_1():
                animate(cube_2, tween="linear", duration=0.3, pos=(334, cube_2.y), on_finished=move_left_cube_2_2)

            animate(cube_2, tween="linear", duration=0.1, pos=(cube_2.x, 416), on_finished=move_left_cube_2_1)

def update(dt):
    global mode, playing, dead, current_menu_frame, menu_frame_delay

    if mode in ["menu", "pause", "level_select", "level_passed", "level_not_passed"]:
        playing = False
    elif mode == "level_1":
        player_movement()
        update_death_animation()
        level_1()

        if player.colliderect(door):
            animate(door, tween="linear", duration=0.5, pos=(door.x, (platform_3.top+160)))
            player.x = 3000
            player.y = -3000
            playing = False
            clock.schedule_unique(end_level, 2)

        if player.bottom >= HEIGHT and not dead:
            dead = True
            playing = False
            player.image = death_frames[0]
            clock.schedule_unique(end_level, 2)

    elif mode == "level_2":
        player_movement()
        update_death_animation()
        level_2()

    if mode == "menu":
        menu_frame_delay += 1
        if menu_frame_delay >= 8:
            current_menu_frame = (current_menu_frame + 1) % len(menu_frames)
            title.image = menu_frames[current_menu_frame]
            menu_frame_delay = 0

# CONTROLES DE TECLADO
def on_key_down(key):
    global speed_y, jumping, playing, mode, last_mode

    if playing:
        if (key == keys.SPACE or key == keys.W or key == keys.UP) and not jumping:
            speed_y = -22
            jumping = True
            player.y -= 2

    if key == keys.ESCAPE:
        if mode in ["level_1", "level_2"]:
            last_mode = mode
            mode = "pause"
        elif mode == "pause":
            mode = last_mode
            playing = True

# CONTROLES DE RATON
def on_mouse_down(pos, button):
    global mode, last_mode, level_1_prepared, level_2_prepared

    if mode == "menu" and button == mouse.LEFT:
        if play_button.collidepoint(pos):
            last_mode = mode
            mode = "level_select"

        elif quit_button.collidepoint(pos):
            exit()

    elif mode in ["level_select", "pause", "level_passed", "level_not_passed"] and button == mouse.LEFT:
        if menu_button.collidepoint(pos):
            last_mode = mode
            mode = "menu"

        elif mode == "level_select":
            if level_1_button.collidepoint(pos):
                last_mode = mode
                mode = "level_1"
                level_1_prepared = False

            elif level_2_button.collidepoint(pos):
                last_mode = mode
                mode = "level_2"
                level_2_prepared = False

        elif mode in ["pause", "level_passed", "level_not_passed"]:
            if reset_button.collidepoint(pos):
                mode = last_mode
                if mode == "level_1":
                    level_1_prepared = False
                elif mode == "level_2":
                    level_2_prepared = False

def end_level():
    global playing, mode, last_mode

    if dead:
        last_mode = mode
        mode = "level_not_passed"

    elif not dead:
        last_mode = mode
        mode = "level_passed"
