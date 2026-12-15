from wheel_control import WheelControl
import wheel_control
from gpiozero import Robot
from map import Map
from chat import Chat
from udp import udprecv
from responce import res
import threading

def main():

    robot = Robot(left = (17,18),right = (19,20))
    wheelControl = WheelControl(robot)
    map = Map()
    udp = udprecv(wheelControl)
    thread_udp = threading.Thread(target=udp.recv)
    thread_udp.start()
    #質問から回答までする関数
    answer = res()
    answer = list(answer)
    
    for char in answer:
        wheelControl.go_point(map.get_pos_by_letter(char))
    

    question = input("plz enter question") 
    #質問回答処理
    # answer = "あきす"
    # #有効な文字だけかを確認
    # answer = list(answer)
    # for char in answer:
    pos = wheel_control.Position()
    pos.x = 300
    pos.y = 300

    wheelControl.go_point(pos)
if __name__ == "__main__":
    main()