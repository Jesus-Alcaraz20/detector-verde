import numpy as np
import cv2
import Lvideo_apo

cap = cv2.VideoCapture(0)
color = [0,255,0]
pizarra_base = np.zeros((150,250,3),dtype=np.uint8)
cv2.line(pizarra_base, (125,1), (125,1), (255,0,0), 3)
cv2.line(pizarra_base, (110,1), (110,1), (255,0,0), 3)
cv2.putText(pizarra_base, "Apolonio y Eduardo", (50,15),cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0,0,255), 1)
cuenta_verde=0
obj_det=False

while(cap.isOpened()):
    verde_ini = np.array([38, 31, 23])
    verde_fin = np.array([97, 255, 255])
    azul_ini = np.array([110,50,50])
    azul_fin = np.array([130,255,255])
    ret, frame = cap.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    frame_gris = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    ret, frame_bin = cv2.threshold(frame_gris,127,255,cv2.THRESH_BINARY)
    mask = cv2.inRange(hsv, verde_ini, verde_fin)
    roi = mask[1:480,250:450]
    verdele = cv2.countNonZero(roi)
    print(verdele," ",cuenta_verde)
    if(verdele > 21000 and obj_det == False):
        cuenta_verde=cuenta_verde+1
        obj_det=True
    
    elif(verdele < 20999):
        obj_det=False
    
    pizarra = pizarra_base.copy()
    contador_text = "Verdes" + str(cuenta_verde)
    cv2.putText(pizarra, contador_text, (50,40), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0,255,0), 1)

    #mask2 = cv2.inRange(hsv, verde_ini, verde_fin)
    #res = cv2.bitwise_and(frame,frame,mask=mask)
   
    cv2.imshow('Ventana', mask)
    cv2.imshow('pizarra', pizarra)
    cv2.imshow('Area conteo', roi)
    #cv2.imshow('Ventana2', mask2)
    if (cv2.waitKey(1) & 0xFF == ord('q')):
        break
    elif(cv2.waitKey(1) & 0xFF == ord('t')):
        color = [255,0,0]
    elif(cv2.waitKey(1) & 0xFF == ord('y')):
        color = [0,255,0]
    elif(cv2.waitKey(1) & 0xFF == ord('u')):
        color = [0,0,255]
cap.release()
cv2.destroyAllWindows()