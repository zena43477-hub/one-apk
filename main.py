import sys, os, types, traceback
try:
    import numpy
except ImportError:
    sys.modules["numpy"] = types.ModuleType("numpy")

import pygame

_st = {"real": None, "virt": None, "scale": 1.0, "ox": 0, "oy": 0}
_real_set_mode = pygame.display.set_mode
_real_flip = pygame.display.flip
_real_get = pygame.event.get
_real_get_pos = pygame.mouse.get_pos


def _set_mode(size=(0, 0), *args, **kwargs):
    real = _real_set_mode((0, 0))
    w, h = int(size[0]), int(size[1])
    virt = pygame.Surface((w, h))
    rw, rh = real.get_size()
    s = min(rw / w, rh / h)
    _st["real"] = real
    _st["virt"] = virt
    _st["scale"] = s
    _st["ox"] = int((rw - w * s) / 2)
    _st["oy"] = int((rh - h * s) / 2)
    return virt


def _flip():
    if _st["real"] is None:
        return
    w, h = _st["virt"].get_size()
    s = _st["scale"]
    scaled = pygame.transform.scale(_st["virt"], (int(w * s), int(h * s)))
    _st["real"].fill((0, 0, 0))
    _st["real"].blit(scaled, (_st["ox"], _st["oy"]))
    _real_flip()


def _update(*args, **kwargs):
    _flip()


def _fix(pos):
    s = _st["scale"]
    return (int((pos[0] - _st["ox"]) / s), int((pos[1] - _st["oy"]) / s))


def _get(*args, **kwargs):
    out = []
    for e in _real_get(*args, **kwargs):
        if _st["real"] is not None and hasattr(e, "pos"):
            d = dict(e.dict)
            d["pos"] = _fix(e.pos)
            e = pygame.event.Event(e.type, d)
        out.append(e)
    return out


def _get_pos():
    return _fix(_real_get_pos())


pygame.display.set_mode = _set_mode
pygame.display.flip = _flip
pygame.display.update = _update
pygame.event.get = _get
pygame.mouse.get_pos = _get_pos


def show_error(text):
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
