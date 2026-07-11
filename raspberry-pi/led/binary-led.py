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


def display_number(number: int):
    """Display an 8-bit number on the LEDs."""
    print(f"\nDecimal: {number}")
    print(f"Binary : {number:08b}")

    for led_num in range(1, 9):
        led = LEDS[led_num]
        bit = (number >> (led_num - 1)) & 1

        GPIO.output(led.gpio, GPIO.LOW if bit else GPIO.HIGH)


try:
    while True:
        user_input = input("\nEnter a number (0-255) or 'q' to quit: ").strip()

        if user_input.lower() == "q":
            break

        try:
            number = int(user_input)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if not 0 <= number <= 255:
            print("Number must be between 0 and 255.")
            continue

        display_number(number)

except KeyboardInterrupt:
    print("\nExiting...")

finally:
    GPIO.cleanup()
    print("GPIO cleaned up.")