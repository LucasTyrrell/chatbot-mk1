import pygame
import shared_state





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

def run_ui():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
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

        pygame.draw.rect(screen, (40, 40, 60), user_box, border_radius=8)
        pygame.draw.rect(screen, (40, 60, 40), bot_box, border_radius=8)

        draw_wrapped_text(screen, f"You: {shared_state.user_text}", font, (200, 200, 255), user_box)
        draw_wrapped_text(screen, f"Jarvis: {shared_state.bot_text}", font, (200, 255, 200), bot_box)

        pygame.display.flip()
        clock.tick(30)

pygame.quit()