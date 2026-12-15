import cv2
from PIL import Image
import numpy as np
from socket import *
import pickle
import time

aruco = cv2.aruco
dictionary = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
parameters = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(dictionary, parameters)

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
#cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc("Y", "U", "Y", "V"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 640)
cap.set(cv2.CAP_PROP_FPS, 30)

cv2.namedWindow("capture", cv2.WINDOW_NORMAL)

class udpsend():
    def __init__(self):
        SrcIP = "10.22.249.39"
        SrcPort = 8081
        self.SrcAddr = (SrcIP, SrcPort)

        DstIP = "10.22.255.222"
        DstPort = 8081
        self.DstAddr = (DstIP, DstPort)

        self.udpClntSock = socket(AF_INET, SOCK_DGRAM)
        self.udpClntSock.bind(self.SrcAddr)

    def send(self):
        global data
        tmp = pickle.dumps(data)
        self.udpClntSock.sendto(tmp, self.DstAddr)
udp = udpsend()
while (True):
    ret, img = cap.read()
    if not ret:
        continue
    
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    corners, ids, rejectedImgPoints = detector.detectMarkers(img)
    
    for i, corner in enumerate(corners):
        if i != 0:
            break
        points = corner[0].astype(np.int32)
        cv2.polylines(img, [points], True, (255, 0, 0))
        cv2.putText(img, str(points[0]), tuple(points[0]), cv2.FONT_HERSHEY_PLAIN, 1,(100,0,100), 2)
        cv2.putText(img, str(points[1]), tuple(points[1]), cv2.FONT_HERSHEY_PLAIN, 1,(0,255,0), 2)
        cv2.putText(img, str(points[2]), tuple(points[2]), cv2.FONT_HERSHEY_PLAIN, 1,(0,0,255), 2)
        cv2.putText(img, str(points[3]), tuple(points[3]), cv2.FONT_HERSHEY_PLAIN, 1,(255,0,0), 2)
        mid = ((points[0][0] + points[1][0] + points[2][0] + points[3][0]) / 4, (points[0][1] + points[1][1] + points[2][1] + points[3][1]) / 4)
        front = ((points[0][0] + points[1][0]) / 2, (points[0][1] + points[1][1]) / 2)
        global data
        data = (mid, front)
        udp.send()
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.imshow("capture", img)
    if cv2.waitKey(10) & 0xFF == ord("q"):
        break
cv2.destroyAllWindows()

