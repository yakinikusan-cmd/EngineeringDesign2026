from wheel_control import WheelControl
from gpiozero import Robot
from map import Map
from chat import Chat

def main():

    robot = Robot(left = (17,18),right = (19,20))
    wheelControl = WheelControl(robot)
    map = Map()

    question = input("plz enter question") 
    #質問回答処理
    answer = "かいとう"
    #有効な文字だけかを確認
    answer = list(answer)
    for char in answer:
        WheelControl.go_point(Map.get_pos_by_letter(char))
if __name__ == "__main__":
    main()