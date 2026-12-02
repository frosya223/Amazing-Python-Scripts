
import psutil
from plyer import notification
import time

threshold = int(input("Enter the threshold: "))

battery = psutil.sensors_battery()

if battery is None:
    print("Battery information is unavailable.")
    exit()

percent = battery.percent

while True:
    battery = psutil.sensors_battery()

    if battery is None:
        print("Battery information is unavailable.")
        break

    cur_per = battery.percent
    change = cur_per - percent
    diff = abs(change)

    if diff >= threshold:
        notification.notify(
            title="Battery Percentage",
            message=f"{cur_per}% Battery Remaining",
            timeout=5
        )
        percent = cur_per

    time.sleep(60)
