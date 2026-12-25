
import cv2
import pygame
import numpy as np
import sys

# Settings
VIDEO_PATH = "eye.mp4"
COLS = 140
ASCII_CHARS = " .:-=+*#%@"

# Initialize pygame
pygame.init()

font = pygame.font.SysFont("Courier New", 10, bold=True)
CELL_W = font.size("A")[0]
CELL_H = font.get_linesize()

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Error: Cannot open video!")
    sys.exit()

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30

# Read first frame
ret, frame = cap.read()

if not ret:
    print("No frames found!")
    sys.exit()

h, w = frame.shape[:2]

ROWS = int(COLS * h / w * CELL_W / CELL_H)

screen = pygame.display.set_mode(
    (COLS * CELL_W, ROWS * CELL_H)
)

pygame.display.set_caption("ASCII Video Player")

clock = pygame.time.Clock()
num_chars = len(ASCII_CHARS) - 1

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    if not ret:
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Resize frame
    small = cv2.resize(gray, (COLS, ROWS))

    # Normalize brightness
    small = cv2.normalize(
        small, None, 0, 255, cv2.NORM_MINMAX
    )

    # Convert pixels into ASCII characters
    screen.fill((0, 0, 0))

    for y in range(ROWS):
        for x in range(COLS):

            brightness = small[y, x]

            index = int(brightness / 255 * num_chars)

            char = ASCII_CHARS[index]

            if char != " ":
                text = font.render(
                    char, True, (255, 255, 255)
                )

                screen.blit(
                    text,
                    (x * CELL_W, y * CELL_H)
                )

    pygame.display.flip()

    clock.tick(fps)

    # Read next frame
    ret, frame = cap.read()

cap.release()
pygame.quit()


'''
import cv2
import pygame
import numpy as np
import sys

# Settings
VIDEO_PATH = "eye.mp4"
ASCII_CHARS = " .:-=+*#%@"

# Initialize pygame
pygame.init()

font = pygame.font.SysFont("Courier New", 10, bold=True)

CELL_W = font.size("A")[0]
CELL_H = font.get_linesize()

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Error: Cannot open video!")
    pygame.quit()
    sys.exit()

# Get FPS
fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    fps = 30

# Read first frame
ret, frame = cap.read()

if not ret:
    print("No frames found!")
    cap.release()
    pygame.quit()
    sys.exit()

# Original video dimensions
h, w = frame.shape[:2]

# Fullscreen mode
screen = pygame.display.set_mode(
    (0, 0),
    pygame.FULLSCREEN
)

pygame.display.set_caption("ASCII Video Player")

SCREEN_W, SCREEN_H = screen.get_size()

# Calculate maximum columns and rows
max_cols_width = SCREEN_W // CELL_W

max_cols_height = int(
    SCREEN_H * w / (h * CELL_W)
)

COLS = min(max_cols_width, max_cols_height)

ROWS = int(
    COLS * h / w * CELL_W / CELL_H
)

# Center video
VIDEO_W = COLS * CELL_W
VIDEO_H = ROWS * CELL_H

OFFSET_X = (SCREEN_W - VIDEO_W) // 2
OFFSET_Y = (SCREEN_H - VIDEO_H) // 2

clock = pygame.time.Clock()

num_chars = len(ASCII_CHARS) - 1

running = True

while running:

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

    # Replay video when finished
    if not ret:

        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

        ret, frame = cap.read()

        if not ret:
            break

    # Convert frame to grayscale
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Resize frame
    small = cv2.resize(
        gray,
        (COLS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    # Normalize brightness
    small = cv2.normalize(
        small,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )

    # Black background
    screen.fill((0, 0, 0))

    # Convert pixels into ASCII characters
    for y in range(ROWS):

        for x in range(COLS):

            brightness = small[y, x]

            index = int(
                brightness / 255 * num_chars
            )

            char = ASCII_CHARS[index]

            if char != " ":

                text = font.render(
                    char,
                    True,
                    (255, 255, 255)
                )

                screen.blit(
                    text,
                    (
                        OFFSET_X + x * CELL_W,
                        OFFSET_Y + y * CELL_H
                    )
                )

    # Update display
    pygame.display.flip()

    # Maintain video FPS
    clock.tick(fps)

    # Read next frame
    ret, frame = cap.read()

# Release resources
cap.release()

pygame.quit()
sys.exit()
'''