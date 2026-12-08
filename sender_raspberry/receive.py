from socket import *
import pickle
class udprecv():
    def __init__(self):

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
            break

global data
udp = udprecv()     # クラス呼び出し
while True:
    udp.recv()          # 関数実行
    ans = pickle.loads(data)
    print(ans)