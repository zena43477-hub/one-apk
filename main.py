import sys, os, types, traceback
try:
    import numpy
except ImportError:
    sys.modules["numpy"] = types.ModuleType("numpy")

def show_error(text):
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((720, 1280))
    font = pygame.font.Font(None, 28)
    lines = []
    for raw in text.splitlines():
        while len(raw) > 48:
            lines.append(raw[:48])
            raw = raw[48:]
        lines.append(raw)
    lines = lines[-38:]
    screen.fill((0, 0, 80))
    y = 20
    for line in lines:
        screen.blit(font.render(line, True, (255, 255, 255)), (10, y))
        y += 32
    pygame.display.flip()
    clock = pygame.time.Clock()
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                return
        clock.tick(10)

try:
    import pgzero.runner
    here = os.path.dirname(os.path.abspath(__file__))
    os.chdir(here)
    sys.argv = ["pgzrun", os.path.join(here, "game.txt")]
       pgzero.runner.main()
except SystemExit:
    pass
except BaseException:
    show_error(traceback.format_exc())
