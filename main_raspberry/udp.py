from socket import *
import pickle
import math
import asyncio
class udprecv():
    def __init__(self,wheelControl):

        self.wheelControl = wheelControl

        SrcIP = "10.22.255.222"                             # 受信元IP
        SrcPort = 8081                                 # 受信元ポート番号
        self.SrcAddr = (SrcIP, SrcPort)                 # アドレスをtupleに格納

        self.BUFSIZE = 1024                             # バッファサイズ指定
        self.udpServSock = socket(AF_INET, SOCK_DGRAM)  # ソケット作成
        self.udpServSock.bind(self.SrcAddr)             # 受信元アドレスでバインド

    def recv(self):
        while True:                                     # 常に受信待ち
            global data , addr
            data, addr = self.udpServSock.recvfrom(self.BUFSIZE)
            decorded = pickle.loads(data)
            angular = math.degrees(math.atan2(decorded[1][1] - decorded[0][1],decorded[1][0] - decorded[0][0]))
            self.wheelControl.set_position(False,decorded[0][0],decorded[0][1],angular)
            #print(f"{self.wheelControl.position.x:.4f},{self.wheelControl.position.y:.4f},{self.wheelControl.position.angular:.4f}")