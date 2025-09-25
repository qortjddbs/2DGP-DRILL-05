from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def handle_events():
    global running, lr, ud
    global x, y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                running = False

running = True
x = 800 // 2
y = 600 // 2
frame = 0
lr = 0
ud = 0

while running:
    clear_canvas()
    background.clip_draw(0, 0, 1280, 1024, 400, 300)
    character.clip_draw(frame*100, 300, 100, 100, x, 300)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()

