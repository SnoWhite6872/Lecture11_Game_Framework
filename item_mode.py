from pico2d import *
import game_framework
from boy import Boy
from pannel import Pannel
import game_world


def init():
    global pannel

    pannel = Pannel()
    game_world.add_object(pannel, 2)
    pass

def finish():
    game_world.remove_object(pannel)
    global pannel
    del pannel

def update():

    if get_time() - logo_start_time > 2.0:
        game_framework.change_mode(title_mode)


def draw():
    clear_canvas()
    image.draw(400, 300)
    update_canvas()
    pass

def handle_events():
    event_list = get_events() #버퍼로부터 모든 입력을 갖고 온다.

    pass