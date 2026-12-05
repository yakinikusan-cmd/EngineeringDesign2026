import pygame
from gpiozero import Robot
from wheel_control import WheelControl

pygame.init()
pygame.joystick.init()
robot = Robot(left = (17,18),right = (19,20))
wheel = WheelControl(robot)

if pygame.joystick.get_count() == 0:
    print("ジョイスティックが見つかりません")
    exit()
joy = pygame.joystick.Joystick(0)
joy.init()
print("使用デバイス:", joy.get_name())

while True:
    pygame.event.pump()

    lx = joy.get_axis(0) #右が正
    ly = joy.get_axis(1) #下が正
    rx = joy.get_axis(2) #右が正

    print(f"{lx:.4f},{ly:.4f},{rx:.4f}")

    wheel.move_wheel(-1 * ly,lx)