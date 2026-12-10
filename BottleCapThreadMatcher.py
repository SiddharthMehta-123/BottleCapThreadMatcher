import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 600, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bottle Cap Thread Matcher [Pygame]")
clock = pygame.time.Clock()

selected_cap = None
matches = {0: 0, 1: 1}  # cap index -> neck index
matched_pairs = {}

font = pygame.font.SysFont("Segoe UI", 16)
title_font = pygame.font.SysFont("Segoe UI", 18, bold=True)

running = True
while running:
    screen.fill((240, 244, 248))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            # Check Cap Tiles (Left column)
            for i in range(2):
                if 80 <= mx <= 200 and (120 + i * 100) <= my <= (180 + i * 100):
                    selected_cap = i
            # Check Neck Slots (Right column)
            for j in range(2):
                if 400 <= mx <= 520 and (120 + j * 100) <= my <= (180 + j * 100):
                    if selected_cap is not None:
                        matched_pairs[selected_cap] = j
                        selected_cap = None

    # Draw Cap Tiles
    for i in range(2):
        col = (191, 219, 254) if selected_cap == i else (255, 255, 255)
        pygame.draw.rect(screen, col, (80, 120 + i * 100, 120, 60), border_radius=6)
        pygame.draw.rect(screen, (59, 130, 246), (80, 120 + i * 100, 120, 60), 2, border_radius=6)
        lbl = font.render(f"Cap Type #{i + 1}", True, (30, 41, 59))
        screen.blit(lbl, (95, 143 + i * 100))

    # Draw Neck Slots
    for j in range(2):
        is_matched = j in matched_pairs.values()
        col = (209, 250, 229) if is_matched else (255, 255, 255)
        pygame.draw.rect(screen, col, (400, 120 + j * 100, 120, 60), border_radius=6)
        pygame.draw.rect(screen, (16, 185, 129), (400, 120 + j * 100, 120, 60), 2, border_radius=6)
        lbl = font.render(f"Neck Slot #{j + 1}", True, (30, 41, 59))
        screen.blit(lbl, (415, 143 + j * 100))

    # Draw connection lines for matched pairs
    for cap_i, neck_j in matched_pairs.items():
        start = (200, 150 + cap_i * 100)
        end = (400, 150 + neck_j * 100)
        pygame.draw.line(screen, (16, 185, 129), start, end, 2)

    # Title and instructions
    title_surf = title_font.render("Bottle Cap Thread Matcher Lab", True, (30, 41, 59))
    instr = font.render("Click a Cap Tile, then click a compatible Neck Slot to thread.", True, (100, 116, 139))
    screen.blit(title_surf, (16, 16))
    screen.blit(instr, (16, 42))

    # Score / status
    score_text = f"Matched: {len(matched_pairs)} / 2"
    score_surf = font.render(score_text, True, (16, 185, 129) if len(matched_pairs) == 2 else (30, 41, 59))
    screen.blit(score_surf, (16, 68))

    if len(matched_pairs) == 2:
        done_surf = title_font.render("All caps threaded! Well done.", True, (16, 185, 129))
        screen.blit(done_surf, (WIDTH // 2 - done_surf.get_width() // 2, HEIGHT - 50))

    if selected_cap is not None:
        hint = font.render(f"Cap #{selected_cap + 1} selected — click a Neck Slot.", True, (59, 130, 246))
        screen.blit(hint, (16, 440))

    pygame.display.flip()
    clock.tick(60)
