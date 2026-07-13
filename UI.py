import pygame
import shared_state

from shared_state import voice_detected, response_in_progress


def draw_wrapped_text(surface, text, font, color, rect):
    words = text.split(" ")
    lines = []
    current_line = ""
    for word in words:
        test_line = f"{current_line} {word}".strip()
        if font.size(test_line)[0] > rect.width - 20:
            lines.append(current_line)
            current_line = word
        else:
            current_line = test_line
    lines.append(current_line)

    y = rect.y + 10
    for line in lines:
        rendered = font.render(line, True, color)
        surface.blit(rendered, (rect.x + 10, y))
        y += font.get_height() + 4

def draw_VAD_waveform(surface, rect):
    pygame.draw.rect(surface, (40, 40, 60), rect, border_radius=8)

    samples = list(shared_state.waveform_display_buffer)

    if len(samples) < 2:
        return

    step = rect.width / len(samples)
    mid_y = rect.y + rect.height // 2
    points = []

    color = (255, 140, 60)

    for index, value in enumerate(samples):
        x = rect.x + index * step
        y = mid_y - int(value * rect.height)
        points.append((x, y))

    pygame.draw.lines(surface, color, False, points, 2)

def draw_shared_state(surface, font, rect):
    pygame.draw.rect(surface, (40, 40, 60), rect, border_radius=8)

    red = (220, 60, 60)
    green = (60, 200, 100)

    if response_in_progress.is_set():
        rendered = font.render("Bot Is Speaking", True, green)
        surface.blit(rendered, (rect.x + 10, rect.y))
    else:
        rendered = font.render("Bot Is Speaking", True, red)
        surface.blit(rendered, (rect.x + 10, rect.y))

    if voice_detected.is_set():
        rendered = font.render("User Is Speaking", True, green)
        surface.blit(rendered, (rect.x + 400, rect.y))
    else:
        rendered = font.render("User Is Speaking", True, red)
        surface.blit(rendered, (rect.x + 400, rect.y))

def run_ui():
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    font = pygame.font.SysFont("arial", 20)
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((20, 20, 20))  # dark background

        user_box = pygame.Rect(20, 20, 760, 260)
        bot_box = pygame.Rect(20, 300, 760, 260)
        wave_box = pygame.Rect(20, 580, 760, 100)
        shared_state_box  = pygame.Rect(20, 680, 760, 100)

        pygame.draw.rect(screen, (40, 40, 60), user_box, border_radius=8)
        pygame.draw.rect(screen, (40, 60, 40), bot_box, border_radius=8)

        draw_wrapped_text(screen, f"You: {shared_state.user_text}", font, (200, 200, 255), user_box)
        draw_wrapped_text(screen, f"Jarvis: {shared_state.bot_text}", font, (200, 255, 200), bot_box)
        draw_VAD_waveform(screen, wave_box)
        draw_shared_state(screen, font, shared_state_box)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()