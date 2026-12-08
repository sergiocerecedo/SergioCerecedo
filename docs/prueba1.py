import cv2
import numpy as np
import time

# Parámetros de pantalla (Centro de la cámara 640x480)
mx = 320
my = 240

# Variables PID
error_x_ant = 0
error_y_ant = 0
integral_x = 0
integral_y = 0

kp = 2.0
kd = 1.0
ki = 0.5

# Control de tiempo inicial
anterior = time.time()

# Inicializar detectores
qr_detector = cv2.QRCodeDetector()
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
aruco_detector = cv2.aruco.ArucoDetector(aruco_dict)

# Abrir la cámara web
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # --- Detección de Código QR ---
    data, points, _ = qr_detector.detectAndDecode(frame)
    if points is not None:
        pts = points.reshape(4, 2)
        cx, cy = np.mean(pts, axis=0).astype(int)
        
        # 1. Cálculo del error (Meta - Dónde estoy)
        error_x = mx - cx
        error_y = my - cy

        # 2. Cálculo del tiempo transcurrido (Delta T)
        actual = time.time()
        dif_tiempo = actual - anterior
        anterior = actual
        
        # Evitar división por cero en el primer ciclo
        if dif_tiempo <= 0:
            dif_tiempo = 1e-3  

        # 3. Derivada del error
        derivada_x = (error_x - error_x_ant) / dif_tiempo
        error_x_ant = error_x
        
        derivada_y = (error_y - error_y_ant) / dif_tiempo
        error_y_ant = error_y

        # 4. Integral del error
        integral_x += error_x * dif_tiempo
        integral_y += error_y * dif_tiempo

        # 5. Salida del Control PID (Velocidades)
        vx = (error_x * kp) + (kd * derivada_x) + (ki * integral_x)
        vy = (error_y * kp) + (kd * derivada_y) + (ki * integral_y)

        # Dibujos en pantalla para el QR
        cv2.polylines(frame, [pts.astype(int)], True, (0, 255, 0), 2)
        cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
        cv2.line(frame, (mx, my), (cx, cy), (127, 127, 127), 2, lineType=cv2.LINE_AA)
        cv2.putText(frame, f"QR E_x:{error_x} E_y:{error_y}", (cx + 10, cy - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # --- Detección de ArUco (Opcional, se mantiene si lo necesitas) ---
    corners, ids, _ = aruco_detector.detectMarkers(frame)
    if ids is not None:
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)

    # Dibujar punto central objetivo en la pantalla
    cv2.circle(frame, (mx, my), 5, (0, 255, 255), -1)

    cv2.imshow("QR + ArUco Detector", frame)

    if cv2.waitKey(1) and 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()