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
    game_world.update()  #아이템 모드에서는 플레이 모드가 유지 되어야 한다.


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()
    pass

def handle_events():
    event_list = get_events() #버퍼로부터 모든 입력을 갖고 온다.

    pass