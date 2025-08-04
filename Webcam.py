
import cv2
from cvzone.HandTrackingModule import HandDetector
import os

# Step 1: Capture photo from webcam
cap = cv2.VideoCapture(0)
status, photo = cap.read()
cv2.imshow("hi" , photo)
cv2.waitKey(10000)
cap.release()
cv2.destroyAllWindows()
def launch_os (num):
    import boto3
    myec2 = boto3.resource("ec2", region_name="ap-south-1")
    myec2.create_instances(
    InstanceType="t2.micro",
    ImageId="ami-0d0ad8bb301edb745",
    MinCount=num,
    MaxCount=num
   )

    
hand_detector = HandDetector()
hands, img = hand_detector.findHands(photo)  # returns hands and image



if hands:
 my_hand = hands[0]
 my_finger_up = hand_detector.fingersUp(my_hand)

    
 if my_finger_up == [1, 1, 1, 1, 1]:
        launch_os(5)
        print("launched4")
 elif my_finger_up == [0, 1, 1, 0, 0]:
        launch_os(2)  
        print("launched3")
 elif my_finger_up == [0, 1, 1, 1, 0]:
        launch_os(3)   # 'start
        print("launched2")
 elif my_finger_up == [0, 1, 1, 1, 1]:
        launch_os(4)   # 'start
        print("launched1")
 elif my_finger_up == [0, 1, 0, 0, 0]:
        launch_os(1)   # 'start
        print("launched")
 else:
        print("Unrecognized gesture:", my_finger_up)
else:
 print("No hand detected.")
