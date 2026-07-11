from dataclasses import dataclass
import RPi.GPIO as GPIO


@dataclass(frozen=True)
class Led:
    color: str
    gpio: int
    pin: int
    led: int


LEDS = {
    1: Led("brown", 26, 37, 1),
    2: Led("red", 17, 11, 2),
    3: Led("orange", 27, 13, 3),
    4: Led("yellow", 22, 15, 4),
    5: Led("green", 23, 16, 5),
    6: Led("blue", 24, 18, 6),
    7: Led("purple", 16, 36, 7),
    8: Led("grey", 25, 22, 8),
}

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

for led in LEDS.values():
    GPIO.setup(led.gpio, GPIO.OUT, initial=GPIO.HIGH)


def display_ascii(char):
    value = ord(char)

    print(f"\nCharacter : '{char}'")
    print(f"ASCII     : {value}")
    print(f"Binary    : {value:08b}")

    for led_num in range(1, 9):
        led = LEDS[led_num]
        bit = (value >> (led_num - 1)) & 1

        GPIO.output(led.gpio, GPIO.LOW if bit else GPIO.HIGH)


try:
    while True:
        user_input = input("\nEnter one ASCII character (or 'q' to quit): ")

        if user_input.lower() == "q":
            break

        if len(user_input) != 1:
            print("Please enter exactly one character.")
            continue

        if ord(user_input) > 255:
            print("Character is outside the ASCII/extended ASCII range.")
            continue

        display_ascii(user_input)

except KeyboardInterrupt:
    print("\nExiting...")

finally:
    GPIO.cleanup()