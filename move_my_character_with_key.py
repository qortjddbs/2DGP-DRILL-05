from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

running = True

while running:
    clear_canvas()
    background.clip_draw(0, 0, 1280, 1024, 400, 300)
    character.clip_draw(0, 100, 100, 100, 400, 300)
    update_canvas()

close_canvas()

