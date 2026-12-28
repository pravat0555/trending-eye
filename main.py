
# import pygame
# import cv2
# import numpy as np
# import random
# import math
# import sys

# # ==========================================
# # NEURAL PIXEL - ASCII IMAGE RECONSTRUCTION
# # ==========================================

# pygame.init()

# # Screen settings
# WIDTH = 1200
# HEIGHT = 750

# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("NEURAL PIXEL | Image Reconstruction")

# clock = pygame.time.Clock()

# # Fonts
# font = pygame.font.SysFont("Consolas", 12, bold=True)
# small_font = pygame.font.SysFont("Consolas", 14)
# title_font = pygame.font.SysFont("Consolas", 23, bold=True)

# # Colors
# BG = (5, 10, 18)
# GREEN = (0, 255, 170)
# WHITE = (220, 245, 240)
# GRAY = (90, 120, 130)

# # ==========================================
# # SETTINGS
# # ==========================================

# IMAGE_PATH = "image.jpg"

# COLS = 100
# CELL_W = 9
# CELL_H = 14

# CHARACTERS = " .:-=+*#%@"

# IMAGE_WIDTH = COLS * CELL_W
# IMAGE_HEIGHT = 500

# START_X = (WIDTH - IMAGE_WIDTH) // 2
# START_Y = (HEIGHT - IMAGE_HEIGHT) // 2

# # Animation settings
# ASSEMBLY_SPEED = 0.055
# FLOAT_AMOUNT = 2.5

# HOVER_RADIUS = 100
# HOVER_STRENGTH = 28

# # ==========================================
# # LOAD IMAGE
# # ==========================================

# image = cv2.imread(IMAGE_PATH)

# if image is None:
#     print("Error: image.jpg not found!")
#     pygame.quit()
#     sys.exit()

# # Convert BGR to RGB
# image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# # Resize image while preserving aspect ratio
# original_h, original_w = image.shape[:2]

# aspect_ratio = original_h / original_w

# rows = int(COLS * aspect_ratio * CELL_W / CELL_H)

# rows = min(rows, int(IMAGE_HEIGHT / CELL_H))

# resized = cv2.resize(image, (COLS, rows))

# # Convert to grayscale only for character selection
# gray = cv2.cvtColor(resized, cv2.COLOR_RGB2GRAY)

# # Center image
# IMAGE_WIDTH = COLS * CELL_W
# IMAGE_HEIGHT = rows * CELL_H

# START_X = (WIDTH - IMAGE_WIDTH) // 2
# START_Y = (HEIGHT - IMAGE_HEIGHT) // 2

# # ==========================================
# # CREATE IMAGE PARTICLES
# # ==========================================

# particles = []

# for y in range(rows):
#     for x in range(COLS):

#         brightness = gray[y, x]

#         char_index = int(
#             brightness / 255 * (len(CHARACTERS) - 1)
#         )

#         character = CHARACTERS[char_index]

#         color = resized[y, x]

#         target_x = START_X + x * CELL_W
#         target_y = START_Y + y * CELL_H

#         # Random starting position from four sides
#         side = random.randint(0, 3)

#         if side == 0:
#             start_x = random.randint(0, WIDTH)
#             start_y = -random.randint(50, 500)

#         elif side == 1:
#             start_x = WIDTH + random.randint(50, 500)
#             start_y = random.randint(0, HEIGHT)

#         elif side == 2:
#             start_x = random.randint(0, WIDTH)
#             start_y = HEIGHT + random.randint(50, 500)

#         else:
#             start_x = -random.randint(50, 500)
#             start_y = random.randint(0, HEIGHT)

#         text_surface = font.render(
#             character,
#             True,
#             tuple(map(int, color))
#         )

#         particles.append({
#             "x": float(start_x),
#             "y": float(start_y),

#             "target_x": target_x,
#             "target_y": target_y,

#             "char": character,
#             "color": tuple(map(int, color)),
#             "surface": text_surface,

#             "phase": random.uniform(0, math.pi * 2),

#             "arrived": False
#         })

# # ==========================================
# # BACKGROUND GRID
# # ==========================================

# def draw_background():

#     screen.fill(BG)

#     # Grid lines
#     for x in range(0, WIDTH, 50):
#         pygame.draw.line(
#             screen,
#             (12, 25, 32),
#             (x, 0),
#             (x, HEIGHT),
#             1
#         )

#     for y in range(0, HEIGHT, 50):
#         pygame.draw.line(
#             screen,
#             (12, 25, 32),
#             (0, y),
#             (WIDTH, y),
#             1
#         )

#     # Corner decorations
#     size = 25
#     margin = 25

#     corners = [
#         (margin, margin),
#         (WIDTH - margin, margin),
#         (margin, HEIGHT - margin),
#         (WIDTH - margin, HEIGHT - margin)
#     ]

#     for x, y in corners:

#         pygame.draw.circle(
#             screen,
#             GREEN,
#             (x, y),
#             3
#         )

# # ==========================================
# # HUD DESIGN
# # ==========================================

# def draw_hud(animation_complete):

#     # Top title
#     title = title_font.render(
#         "NEURAL PIXEL",
#         True,
#         GREEN
#     )

#     screen.blit(title, (35, 25))

#     subtitle = small_font.render(
#         "DIGITAL IMAGE RECONSTRUCTION SYSTEM",
#         True,
#         GRAY
#     )

#     screen.blit(subtitle, (37, 55))

#     # Status
#     status = (
#         "SYSTEM ONLINE"
#         if animation_complete
#         else "RECONSTRUCTING IMAGE..."
#     )

#     status_color = GREEN if animation_complete else (255, 190, 70)

#     status_text = small_font.render(
#         status,
#         True,
#         status_color
#     )

#     screen.blit(
#         status_text,
#         (WIDTH - 280, 35)
#     )

#     # Bottom information
#     controls = small_font.render(
#         "MOUSE : MAGNETIC EFFECT     R : RESTART     ESC : EXIT",
#         True,
#         GRAY
#     )

#     screen.blit(
#         controls,
#         (35, HEIGHT - 35)
#     )

#     # Bottom line
#     pygame.draw.line(
#         screen,
#         (20, 60, 65),
#         (35, HEIGHT - 55),
#         (WIDTH - 35, HEIGHT - 55),
#         1
#     )

# # ==========================================
# # IMAGE FLOATING + HOVER EFFECT
# # ==========================================

# def draw_image(animation_complete, mouse_x, mouse_y, elapsed):

#     all_arrived = True

#     for p in particles:

#         # ----------------------------------
#         # PARTICLE ASSEMBLY
#         # ----------------------------------

#         if not p["arrived"]:

#             dx = p["target_x"] - p["x"]
#             dy = p["target_y"] - p["y"]

#             p["x"] += dx * ASSEMBLY_SPEED
#             p["y"] += dy * ASSEMBLY_SPEED

#             if abs(dx) < 1 and abs(dy) < 1:

#                 p["x"] = float(p["target_x"])
#                 p["y"] = float(p["target_y"])

#                 p["arrived"] = True

#             else:
#                 all_arrived = False

#         # ----------------------------------
#         # SLOW FLOATING ANIMATION
#         # ----------------------------------

#         float_x = 0
#         float_y = 0

#         if animation_complete:

#             float_x = math.sin(
#                 elapsed * 0.7 + p["phase"]
#             ) * FLOAT_AMOUNT

#             float_y = math.cos(
#                 elapsed * 0.6 + p["phase"]
#             ) * FLOAT_AMOUNT

#         draw_x = p["x"] + float_x
#         draw_y = p["y"] + float_y

#         # ----------------------------------
#         # MOUSE HOVER EFFECT
#         # ----------------------------------

#         mouse_dx = draw_x - mouse_x
#         mouse_dy = draw_y - mouse_y

#         distance = math.sqrt(
#             mouse_dx ** 2 + mouse_dy ** 2
#         )

#         hover_x = 0
#         hover_y = 0

#         if distance < HOVER_RADIUS and distance > 0:

#             force = (
#                 (HOVER_RADIUS - distance)
#                 / HOVER_RADIUS
#             )

#             force *= HOVER_STRENGTH

#             hover_x = (
#                 mouse_dx / distance
#             ) * force

#             hover_y = (
#                 mouse_dy / distance
#             ) * force

#         final_x = draw_x + hover_x
#         final_y = draw_y + hover_y

#         # ----------------------------------
#         # DRAW ORIGINAL COLOUR CHARACTER
#         # ----------------------------------

#         screen.blit(
#             p["surface"],
#             (int(final_x), int(final_y))
#         )

#     return all_arrived

# # ==========================================
# # MOUSE ENERGY EFFECT
# # ==========================================

# def draw_mouse_effect(mouse_x, mouse_y):

#     if mouse_x >= 0 and mouse_y >= 0:

#         pygame.draw.circle(
#             screen,
#             (0, 120, 100),
#             (mouse_x, mouse_y),
#             HOVER_RADIUS,
#             1
#         )

#         pygame.draw.circle(
#             screen,
#             GREEN,
#             (mouse_x, mouse_y),
#             3
#         )

# # ==========================================
# # MAIN LOOP
# # ==========================================

# running = True

# animation_complete = False

# start_time = pygame.time.get_ticks()

# while running:

#     clock.tick(60)

#     elapsed = (
#         pygame.time.get_ticks() - start_time
#     ) / 1000

#     mouse_x, mouse_y = pygame.mouse.get_pos()

#     # --------------------------------------
#     # EVENTS
#     # --------------------------------------

#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             running = False

#         if event.type == pygame.KEYDOWN:

#             if event.key == pygame.K_ESCAPE:
#                 running = False

#             # Restart animation
#             if event.key == pygame.K_r:

#                 for p in particles:

#                     side = random.randint(0, 3)

#                     if side == 0:
#                         p["x"] = random.randint(0, WIDTH)
#                         p["y"] = -random.randint(50, 500)

#                     elif side == 1:
#                         p["x"] = WIDTH + random.randint(50, 500)
#                         p["y"] = random.randint(0, HEIGHT)

#                     elif side == 2:
#                         p["x"] = random.randint(0, WIDTH)
#                         p["y"] = HEIGHT + random.randint(50, 500)

#                     else:
#                         p["x"] = -random.randint(50, 500)
#                         p["y"] = random.randint(0, HEIGHT)

#                     p["arrived"] = False

#                 animation_complete = False

#                 start_time = pygame.time.get_ticks()

#     # --------------------------------------
#     # DRAW
#     # --------------------------------------

#     draw_background()

#     all_arrived = draw_image(
#         animation_complete,
#         mouse_x,
#         mouse_y,
#         elapsed
#     )

#     if all_arrived:
#         animation_complete = True

#     draw_mouse_effect(mouse_x, mouse_y)

#     draw_hud(animation_complete)

#     pygame.display.flip()

# # ==========================================
# # EXIT
# # ==========================================

# pygame.quit()
# sys.exit()






import pygame
import cv2
import random
import math
import sys

# ==========================================
# NEURAL PIXEL - DOT IMAGE RECONSTRUCTION
# ==========================================

pygame.init()

# Screen settings
WIDTH = 1200
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NEURAL PIXEL | DOT RECONSTRUCTION")

clock = pygame.time.Clock()

# Fonts
small_font = pygame.font.SysFont("Consolas", 14)
title_font = pygame.font.SysFont("Consolas", 23, bold=True)

# Colors
BG = (5, 10, 18)
GREEN = (0, 255, 170)
GRAY = (90, 120, 130)

# ==========================================
# SETTINGS
# ==========================================

IMAGE_PATH = "image.jpg"

COLS = 150
IMAGE_HEIGHT = 500

DOT_RADIUS = 2

ASSEMBLY_SPEED = 0.055
FLOAT_AMOUNT = 2.5

HOVER_RADIUS = 120
HOVER_STRENGTH = 28

# ==========================================
# LOAD IMAGE
# ==========================================

image = cv2.imread(IMAGE_PATH)

if image is None:
    print("Error: image.jpg not found!")
    pygame.quit()
    sys.exit()

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

original_h, original_w = image.shape[:2]

aspect_ratio = original_h / original_w

rows = int(COLS * aspect_ratio)

rows = min(rows, IMAGE_HEIGHT)

resized = cv2.resize(image, (COLS, rows))

# Calculate dot spacing
CELL_W = 7
CELL_H = 7

IMAGE_WIDTH = COLS * CELL_W
IMAGE_HEIGHT = rows * CELL_H

START_X = (WIDTH - IMAGE_WIDTH) // 2
START_Y = (HEIGHT - IMAGE_HEIGHT) // 2

# ==========================================
# CREATE DOT PARTICLES
# ==========================================

particles = []

for y in range(rows):
    for x in range(COLS):

        color = resized[y, x]

        target_x = START_X + x * CELL_W
        target_y = START_Y + y * CELL_H

        # Random starting position
        side = random.randint(0, 3)

        if side == 0:
            start_x = random.randint(0, WIDTH)
            start_y = -random.randint(50, 500)

        elif side == 1:
            start_x = WIDTH + random.randint(50, 500)
            start_y = random.randint(0, HEIGHT)

        elif side == 2:
            start_x = random.randint(0, WIDTH)
            start_y = HEIGHT + random.randint(50, 500)

        else:
            start_x = -random.randint(50, 500)
            start_y = random.randint(0, HEIGHT)

        particles.append({

            "x": float(start_x),
            "y": float(start_y),

            "target_x": target_x,
            "target_y": target_y,

            "color": tuple(map(int, color)),

            "phase": random.uniform(0, math.pi * 2),

            "radius": random.uniform(1.3, DOT_RADIUS),

            "arrived": False

        })

# ==========================================
# BACKGROUND
# ==========================================

def draw_background():

    screen.fill(BG)

    # Background grid
    for x in range(0, WIDTH, 50):

        pygame.draw.line(
            screen,
            (12, 25, 32),
            (x, 0),
            (x, HEIGHT),
            1
        )

    for y in range(0, HEIGHT, 50):

        pygame.draw.line(
            screen,
            (12, 25, 32),
            (0, y),
            (WIDTH, y),
            1
        )

    # Corner decorations
    corners = [
        (25, 25),
        (WIDTH - 25, 25),
        (25, HEIGHT - 25),
        (WIDTH - 25, HEIGHT - 25)
    ]

    for x, y in corners:

        pygame.draw.circle(
            screen,
            GREEN,
            (x, y),
            3
        )

# ==========================================
# HUD DESIGN
# ==========================================

def draw_hud(animation_complete):

    title = title_font.render(
        "NEURAL PIXEL",
        True,
        GREEN
    )

    screen.blit(title, (35, 25))

    subtitle = small_font.render(
        "DIGITAL DOT RECONSTRUCTION SYSTEM",
        True,
        GRAY
    )

    screen.blit(subtitle, (37, 55))

    status = (
        "SYSTEM ONLINE"
        if animation_complete
        else "RECONSTRUCTING IMAGE..."
    )

    status_color = GREEN if animation_complete else (255, 190, 70)

    status_text = small_font.render(
        status,
        True,
        status_color
    )

    screen.blit(status_text, (WIDTH - 280, 35))

    controls = small_font.render(
        "MOUSE : MAGNETIC EFFECT     R : RESTART     ESC : EXIT",
        True,
        GRAY
    )

    screen.blit(controls, (35, HEIGHT - 35))

    pygame.draw.line(
        screen,
        (20, 60, 65),
        (35, HEIGHT - 55),
        (WIDTH - 35, HEIGHT - 55),
        1
    )

# ==========================================
# DOT ANIMATION
# ==========================================

def draw_image(animation_complete, mouse_x, mouse_y, elapsed):

    all_arrived = True

    for p in particles:

        # Particle assembly
        if not p["arrived"]:

            dx = p["target_x"] - p["x"]
            dy = p["target_y"] - p["y"]

            p["x"] += dx * ASSEMBLY_SPEED
            p["y"] += dy * ASSEMBLY_SPEED

            if abs(dx) < 1 and abs(dy) < 1:

                p["x"] = float(p["target_x"])
                p["y"] = float(p["target_y"])

                p["arrived"] = True

            else:
                all_arrived = False

        # Floating animation
        float_x = 0
        float_y = 0

        if animation_complete:

            float_x = math.sin(
                elapsed * 0.7 + p["phase"]
            ) * FLOAT_AMOUNT

            float_y = math.cos(
                elapsed * 0.6 + p["phase"]
            ) * FLOAT_AMOUNT

        draw_x = p["x"] + float_x
        draw_y = p["y"] + float_y

        # Mouse magnetic effect
        mouse_dx = draw_x - mouse_x
        mouse_dy = draw_y - mouse_y

        distance = math.sqrt(
            mouse_dx ** 2 + mouse_dy ** 2
        )

        hover_x = 0
        hover_y = 0

        if 0 < distance < HOVER_RADIUS:

            force = (
                (HOVER_RADIUS - distance)
                / HOVER_RADIUS
            )

            force *= HOVER_STRENGTH

            hover_x = (mouse_dx / distance) * force
            hover_y = (mouse_dy / distance) * force

        final_x = draw_x + hover_x
        final_y = draw_y + hover_y

        # Draw ONLY DOTS
        pygame.draw.circle(
            screen,
            p["color"],
            (int(final_x), int(final_y)),
            int(p["radius"])
        )

    return all_arrived

# ==========================================
# MOUSE ENERGY EFFECT
# ==========================================

def draw_mouse_effect(mouse_x, mouse_y):

    if mouse_x >= 0 and mouse_y >= 0:

        pygame.draw.circle(
            screen,
            (0, 120, 100),
            (mouse_x, mouse_y),
            HOVER_RADIUS,
            1
        )

        pygame.draw.circle(
            screen,
            GREEN,
            (mouse_x, mouse_y),
            3
        )

# ==========================================
# RESTART ANIMATION
# ==========================================

def restart_animation():

    for p in particles:

        side = random.randint(0, 3)

        if side == 0:
            p["x"] = random.randint(0, WIDTH)
            p["y"] = -random.randint(50, 500)

        elif side == 1:
            p["x"] = WIDTH + random.randint(50, 500)
            p["y"] = random.randint(0, HEIGHT)

        elif side == 2:
            p["x"] = random.randint(0, WIDTH)
            p["y"] = HEIGHT + random.randint(50, 500)

        else:
            p["x"] = -random.randint(50, 500)
            p["y"] = random.randint(0, HEIGHT)

        p["arrived"] = False

# ==========================================
# MAIN LOOP
# ==========================================

running = True

animation_complete = False

start_time = pygame.time.get_ticks()

while running:

    clock.tick(60)

    elapsed = (
        pygame.time.get_ticks() - start_time
    ) / 1000

    mouse_x, mouse_y = pygame.mouse.get_pos()

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r:

                restart_animation()

                animation_complete = False

                start_time = pygame.time.get_ticks()

    # Draw background
    draw_background()

    # Draw image using dots
    all_arrived = draw_image(
        animation_complete,
        mouse_x,
        mouse_y,
        elapsed
    )

    if all_arrived:
        animation_complete = True

    # Mouse effect
    draw_mouse_effect(mouse_x, mouse_y)

    # HUD
    draw_hud(animation_complete)

    pygame.display.flip()

# ==========================================
# EXIT
# ==========================================

pygame.quit()
sys.exit()
