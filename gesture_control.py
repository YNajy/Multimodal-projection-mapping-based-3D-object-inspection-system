import cv2
import mediapipe as mp
import math
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ("127.0.0.1", 5052)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

cap = cv2.VideoCapture(0)

reset_sent = False
last_command = ""

def distance(p1, p2):
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def is_open(hand, tip, pip):
    return hand.landmark[tip].y < hand.landmark[pip].y

while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    label = "NO HAND"
    command = ""

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

        thumb = hand.landmark[4]
        index = hand.landmark[8]
        pinch = distance(thumb, index)

        open_hand = (
            is_open(hand, 8, 6) and
            is_open(hand, 12, 10) and
            is_open(hand, 16, 14) and
            is_open(hand, 20, 18)
        )

        fist = (
            not is_open(hand, 8, 6) and
            not is_open(hand, 12, 10) and
            not is_open(hand, 16, 14) and
            not is_open(hand, 20, 18)
        )

        if pinch < 0.05:
            label = "ZOOM"
            command = "ZOOM"
            reset_sent = False

        elif open_hand:
            label = "ROTATE"
            command = "ROTATE"
            reset_sent = False

        elif fist:
            label = "RESET"
            if not reset_sent:
                command = "RESET"
                reset_sent = True

        else:
            reset_sent = False

    else:
        reset_sent = False

    if command and command != last_command:
        sock.sendto(command.encode(), server_address)
        print("Sent:", command)
        last_command = command

    if not command:
        last_command = ""

    cv2.putText(img, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()