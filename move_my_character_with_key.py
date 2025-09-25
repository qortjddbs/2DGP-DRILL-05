# DRILL #05 제출 - 2022180016 백성윤
from pico2d import *

open_canvas()
background = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def handle_events():
    global running, lr, ud
    global x, y, action
    events = get_events()

    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                running = False
            elif event.key == SDLK_RIGHT:
                lr += 1
                action = 100
            elif event.key == SDLK_LEFT:
                lr -= 1
                action = 0
            elif event.key == SDLK_UP:
                ud += 1
                action = 100
            elif event.key == SDLK_DOWN:
                ud -= 1
                action = 0
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                lr -= 1
                action = 300
            elif event.key == SDLK_LEFT:
                lr += 1
                action = 200
            elif event.key == SDLK_UP:
                ud -= 1
                action = 300
            elif event.key == SDLK_DOWN:
                ud += 1
                action = 200

running = True
x = 800 // 2
y = 600 // 2
frame = 0
lr = 0
ud = 0
action = 300

while running:
    clear_canvas()
    background.clip_draw(0, 0, 1280, 1024, 400, 300)
    character.clip_draw(frame*100, action, 100, 100, x, y)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    if x < 25:
        x = 25
    elif x > 800 - 30:
        x = 800 - 30
    if y < 35:
        y =35
    elif y > 600 - 35:
        y = 600 - 35
    x += lr * 5
    y += ud * 5
    delay(0.05)

close_canvas()

