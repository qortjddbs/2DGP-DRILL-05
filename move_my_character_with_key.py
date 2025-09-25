from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def handle_events():
    pass

running = True
x = 800 // 2
frame = 0

while running:
    clear_canvas()
    background.clip_draw(0, 0, 1280, 1024, 400, 300)
    character.clip_draw(frame*100, 300, 100, 100, x, 300)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()

