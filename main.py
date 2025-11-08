from pygame import *
from settings import *
from keys import create_key_rects, draw_keys

pressed = set()
key_rects = create_key_rects(7)

init()
screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
running = True

while running:
    draw_keys(screen, key_rects, pressed)
    for e in event.get():
        if e.type == QUIT:
            running = False

    if e.type == KEYDOWN:
        k = key.name(e.key)
        if k in sounds:
            sounds[k].play()
            pressed.add(keys_list.index(k))

    if e.type == KEYUP:
        k = key.name(e.key)
        if k in KEYS:
            pressed.discard(keys_list.index(k))

    if e.type == MOUSEBUTTONDOWN:
        for i, r in enumerate(key_rects):
            if r.collidepoint(e.pos):
                sounds[keys_list[i]].play()
                pressed.add(i)

    if e.type == MOUSEBUTTONUP:
        for i, r in enumerate(key_rects):
            if i in pressed and r.collidepoint(e.pos):
                pressed.remove(i)

    screen.fill(WHITE)
    display.update()