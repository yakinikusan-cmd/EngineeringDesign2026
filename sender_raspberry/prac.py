import cv2

for backend_name, backend in [("DSHOW", cv2.CAP_DSHOW), ("MSMF", cv2.CAP_MSMF)]:
    print(f"--- {backend_name} ---")
    for i in range(4):
        cap = cv2.VideoCapture(i, backend)
        ret, frame = cap.read()
        print(f"番号 {i}: ret={ret}")
        cap.release()
