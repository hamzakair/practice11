import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint App")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 102, 204)

drawing = False
start_pos = None
mode = "square"

class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def draw(self):
        pygame.draw.rect(screen, GRAY, self.rect)
        font = pygame.font.SysFont(None, 24)
        text_surface = font.render(self.text, True, BLACK)
        screen.blit(text_surface, (self.rect.x + 5, self.rect.y + 5))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

buttons = [
    Button(10, 10, 120, 30, "Square"),
    Button(140, 10, 120, 30, "Right Tri"),
    Button(270, 10, 150, 30, "Equilateral"),
    Button(430, 10, 120, 30, "Rhombus")
]

def draw_square(start, end):
    size = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
    pygame.draw.rect(screen, BLUE, (start[0], start[1], size, size), 2)

def draw_right_triangle(start, end):
    points = [
        start,
        (start[0], end[1]),
        end
    ]
    pygame.draw.polygon(screen, BLUE, points, 2)

def draw_equilateral_triangle(start, end):
    side = abs(end[0] - start[0])
    height = side * math.sqrt(3) / 2

    p1 = (start[0], start[1])
    p2 = (start[0] + side, start[1])
    p3 = (start[0] + side / 2, start[1] - height)

    pygame.draw.polygon(screen, BLUE, [p1, p2, p3], 2)

def draw_rhombus(start, end):
    cx = (start[0] + end[0]) // 2
    cy = (start[1] + end[1]) // 2

    dx = abs(end[0] - start[0]) // 2
    dy = abs(end[1] - start[1]) // 2

    points = [
        (cx, cy - dy),
        (cx + dx, cy),
        (cx, cy + dy),
        (cx - dx, cy)
    ]

    pygame.draw.polygon(screen, BLUE, points, 2)

screen.fill(WHITE)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            for btn in buttons:
                if btn.is_clicked(pos):
                    mode = btn.text.lower()
                    break
            else:
                drawing = True
                start_pos = pos

        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                end_pos = event.pos

                if mode == "square":
                    draw_square(start_pos, end_pos)
                elif mode == "right tri":
                    draw_right_triangle(start_pos, end_pos)
                elif mode == "equilateral":
                    draw_equilateral_triangle(start_pos, end_pos)
                elif mode == "rhombus":
                    draw_rhombus(start_pos, end_pos)

                drawing = False

    for btn in buttons:
        btn.draw()

    pygame.display.flip()