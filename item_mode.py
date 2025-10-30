from pico2d import *
import game_framework
from boy import Boy
from pannel import Pannel
import game_world
import play_mode

def init():
    global pannel

    pannel = Pannel()
    game_world.add_object(pannel, 2)
    pass

def finish():
    global pannel

    game_world.remove_object(pannel)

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
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.pop_mode()
            elif event.key == SDLK_0:
                play_mode.boy.item = None
                game_framework.pop_mode()
            elif event.key == SDLK_1:
                play_mode.boy.item = 'Ball'
                game_framework.pop_mode()
            elif event.key == SDLK_2:
                play_mode.boy.item = "Big_Ball"
                game_framework.pop_mode()

    pass

def pause():
    pass
def resume():
    pass