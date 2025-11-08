import math
import os
from turtledemo.penrose import start
import cv2
import numpy as np
cap = cv2.VideoCapture(0)

if 1>0:
    try:
        ret, frame = cap.read()
        frame = cv2.flip(frame,1)
        kernel = np.ones((3,3),np.uint8)

        roi = frame[100:300, 100:300]

        cv2.rectangle(frame,(100,100),(300,300),(0,255,0),0)
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

        lower_skin = np.array([0,20,70],dtype=np.uint8)
        upper_skin = np.array([20,255,255], dtype= np.uint8)

        mask = cv2.inRange(hsv,lower_skin,upper_skin)

        mask = cv2.dilate(mask,kernel,iterations = 4)

        mask = cv2.GaussianBlur(mask,(5,5),100)

        contours , hierarchy = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        cnt = max(contours, key= lambda x: cv2.contourArea(x))

        epsilon = 0.0005*cv2.arcLength(cnt,True)
        approx = cv2.approxPolyDP(cnt, epsilon, True)

        hull = cv2.convexHull(cnt)


        areahull = cv2.contourArea(hull)
        areacnt = cv2.contourArea(cnt)

        arearatio = ((areahull-areacnt)/areacnt)*100

        hull =cv2.convexHull(approx, returnPoints = False)
        defects = cv2.convexityDefects(approx, hull)

        l=0

        pc = (100,100)

        a = math.sqrt((end[0] - start[0])**2 + (end[1] - start[1]**2))
        b = math.sqrt((far[0] - start[0])**2 + (far[1] - start[1]**2))
        c = math.sqrt((end[0] - far[0])**2 + (end[1] - far[1]**2))
        s = (a+b+c)/2
        ar = math.sqrt(s*(s-a)*(s-b)*(s-c))

        d = (2*ar)/a

        angle = math.acos((b**2 + c**2 - a**2)/(2*b*c)) * 57

        if angle <= 90 and d>30:
            l+= 1
            cv2.circle(roi, far, 3, [255,0,0], -1)

        cv2.line(roi, start, end,[0,255,0], 2)

        l+=1

        font = cv2.FONT_HERSHEY_SIMPLEX

        if l==1:
            if areacnt<2000:
                cv2.putText(frame,'esperando dados',(0,50),font, 2, (0,0,255),3, cv2.LINE_AA)
            else:
                executado = False
                if arearatio<12 and not executado:
                    cv2.putText(frame,'0 = Navegador',(0,50), font, 2, (0,0,255), 3, cv2.LINE_AA)
                    os.system("start Chrome.exe --window-size=600,400")
                    executado = True

                elif arearatio<17.5:
                    cv2.putText(frame,'ok, abra o sublime',(0,50), font, 2, (0,0,255), 3, cv2.LINE_AA)
                    os.system("star Arduino IDE.exe")

                else:
                    cv2.putText(frame,'1 = word',(0,50), font, 2, (0,0,255), 3, cv2.LINE_AA)
                    os.system("start WINWORD.EXE --window-size=600,400")

        elif l==2:
            cv2.putText(frame, '2 = Excel',(0,50), font, 2, (0,0,255), 3, cv2.LINE_AA)
            os.system('start Excel.exe --window-size= 600,400')

        elif l==3:
            if arearatio<27:
                cv2.putText(frame, '3 = Power Point', (0, 50), font, 2, (0, 0, 255),3, cv2.LINE_AA)
                os.system("start POWERPNT.EXE --window-size=600,400")

            else:
                cv2.putText(frame, '0 = Navegador', (0, 50), font, 2, (0, 0, 255), 3,cv2.LINE_AA)

        cv2.imshow('mask',mask)
        cv2.imshow('frame', frame)
        cv2.waitKey(0)

