# activating virutal environment:
# source ./venv/bin/activate   

import pygame, random

pygame.init()

window_width = 1256
window_height = 976
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('Puzzle It Out')

FPS = 10
clock = pygame.time.Clock()

white = (255, 255, 255)
black = (0, 0, 0)
transparent_green = (93, 126, 86, 0.85)
green = (165, 205, 151)
blue = (112, 141, 147)
dark_blue = (60, 86, 115)

start_bg = pygame.image.load('start_bg.jpg')
bg_rect = start_bg.get_rect()
bg_rect.topleft = (0, 0)

puzzle1 = pygame.image.load('puzzle1.jpg')
puzzle1_rect = puzzle1.get_rect()
puzzle1_rect.topleft = (0, 0)

title_font = pygame.font.Font('MountainsofChristmas-Regular.ttf', 72)
odaberi_font = pygame.font.Font('Radley-Regular.ttf', 40)
izbori_font = pygame.font.Font('Nunito-SemiBold.ttf', 30)

# početni ekran
title_text = title_font.render('Puzzle It Out', True, white)
title_rect = title_text.get_rect()
title_rect.center = (window_width // 2, window_height // 2 - 80)

odaberi_text = odaberi_font.render('Odaberite puzzle:', True, white)
odaberi_rect = odaberi_text.get_rect()
odaberi_rect.center = (window_width // 2, window_height // 2 - 20)

ud_text = izbori_font.render("Pritisni 'U' za umjetničko djelo", True, green)
ud_rect = ud_text.get_rect()
ud_rect.center = (window_width // 2, window_height // 2 + 40)

fs_text = izbori_font.render("Pritisni 'F' za filmsku scenu", True, green)
fs_rect = fs_text.get_rect()
fs_rect.center = (window_width // 2, window_height // 2 + 90)

# Treća opcija?

# završni ekran
bravo_text = title_font.render('Bravo!', True, blue)
bravo_rect = bravo_text.get_rect()
bravo_rect.center = (window_width // 2, window_height // 2)

opet_text = izbori_font.render('Pritisnite razmaknicu za ponovno igranje.', True, white)
opet_rect = opet_text.get_rect()
opet_rect.center = (window_width // 2, window_height // 2 + 50)

selected_piece = None
is_game_over = False
show_start_screen = True

rows = None
cols = None

cell_width = None
cell_height = None

cells = []

def start_game(mode):
    global cells, cell_width, cell_height, show_start_screen
    rows = mode
    cols = mode
    num_cells = rows * cols
    cell_width = window_height //rows
    cell_height = window_height // cols

    cell = []
    rand_indexes = list(range(0, num_cells))

    for i in range(num_cells):
        x = (i % rows) * cell_width
        y = (i // cols) * cell_height
        rect = pygame.Rect(x, y, cell_width, cell_height)
        rand_pos = random.choice(rand_indexes)
        rand_indexes.remove(rand_pos)
        cells.append({'rect':rect, 'border': white, 'order': i, 'pos': rand_pos})

    show_start_screen = False


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if is_game_over:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_SPACE]:
                    is_game_over = False
                    show_start_screen = True
            
            if show_start_screen:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_u]:
                    start_game(3)
                elif keys[pygame.K_f]:
                    start_game(4)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not is_game_over:
            mouse_pos = pygame.mouse.get_pos()
            
            for cell in cells:
                rect = cell['rect']
                order = cell['order']

                if rect.collidepoint(mouse_pos):
                    if not selected_piece:
                        selected_piece = cell
                        cell['border'] = dark_blue

                    else:
                        current_piece = cell
                        if current_piece['order'] != selected_piece['order']:
                            temp = selected_piece['pos']
                            cells[selected_piece['order']]['pos'] = cells[current_piece['order']]['pos']
                            cells[current_piece['order']]['pos'] = temp

                            cells[selected_piece['order']]['border'] = white
                            selected_piece = None

                            # provjera završetka igre
                            is_game_over = True
                            for cell in cells:
                                if cell['order'] != cell['pos']:
                                    is_game_over = False
            
    if show_start_screen:
        screen.blit(start_bg, bg_rect)
        screen.blit(title_text, title_rect)
        screen.blit(odaberi_text, odaberi_rect)
        screen.blit(ud_text, ud_rect)
        screen.blit(fs_text, fs_rect)

    else:
        screen.fill(white)


        if not is_game_over:
            for i, val in enumerate(cells):
                pos = cells[i]['pos']
                piece_area = pygame.Rect(cells[pos]['rect'].x, cells[pos]['rect'].y, cell_width, cell_height)
                screen.blit(puzzle1, cells[i]['rect'], piece_area)
                pygame.draw.rect(screen, cells[i]['border'], cells[i]['rect'], 1)

        else:
            screen.blit(puzzle1, puzzle1_rect)
            screen.blit(bravo_text, bravo_rect)
            screen.blit(opet_text, opet_rect)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()