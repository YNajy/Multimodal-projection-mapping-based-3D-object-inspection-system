import speech_recognition as sr
import socket

# Socket setup
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ("127.0.0.1", 5052)

recognizer = sr.Recognizer()
mic = sr.Microphone()

recognizer.energy_threshold = 300
recognizer.pause_threshold = 0.6
recognizer.dynamic_energy_threshold = True


def send_command(command):
    sock.sendto(command.encode(), server_address)
    print("Sent:", command)


def detect_command(text):
    text = text.lower().strip()

    # Gesture-related voice commands
    if "spin" in text or "rotate" in text:
        return "ROTATE"

    if "zoom" in text or "closer" in text:
        return "ZOOM"

    if "reset" in text or "restart" in text:
        return "RESET"

    # Component commands
    if "head" in text:
        return "HEAD"

    if (
        "left arm" in text
        or "left hand" in text
        or "left-hand" in text
    ):
        return "LEFT_ARM"

    if (
        "right arm" in text
        or "right hand" in text
        or "right-hand" in text
        or "brighton" in text
    ):
        return "RIGHT_ARM"

    if "left leg" in text:
        return "LEFT_LEG"

    if "right leg" in text:
        return "RIGHT_LEG"

    # General fallback commands
    if "arm" in text or "hand" in text:
        return "ARM"

    if "leg" in text:
        return "LEG"

    return None


print("Voice control started...")
print("Say: head, left arm, right arm, left leg, right leg, rotate, zoom, or reset")

while True:
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("\nListening...")
        audio = recognizer.listen(source, phrase_time_limit=3)

    try:
        text = recognizer.recognize_google(audio).lower()
        print("You said:", text)

        command = detect_command(text)

        if command is not None:
            send_command(command)
        else:
            print("No matching command")

    except sr.UnknownValueError:
        print("Could not understand")

    except sr.RequestError as e:
        print("API error:", e)