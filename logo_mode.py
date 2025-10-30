from pico2d import *


image = None
running = True
logo_start_time = 0

def init():
    global image, running, logo_start_time
    image = load_image('tuk_created.png')
    running = True
    logo_start_time = get_time()
    pass

def finish():
    global image
    del image

def update():
    global running
    if get_time() - logo_start_time > 2.0:
        running = False


def draw():
    clear_canvas()
    image.draw(400, 300)
    update_canvas()
    pass

def handle_events():
    event_list = get_events() #버퍼로부터 모든 입력을 갖고 온다.

    pass