import csv
import os
from device import Sensor, Computer, Printer

# List to store devices
devices = []


# Save devices in a file
def save_devices():
    file = open("devices.txt", "w", newline="")
    writer = csv.writer(file)

    for d in devices:

        if isinstance(d, Sensor):
            writer.writerow(["Sensor", d.get_device_id(),
                             d.get_name(), d.get_location(),
                             d.temperature])

        elif isinstance(d, Computer):
            writer.writerow(["Computer", d.get_device_id(),
                             d.get_name(), d.get_location(),
                             d.status])

        elif isinstance(d, Printer):
            writer.writerow(["Printer", d.get_device_id(),
                             d.get_name(), d.get_location(),
                             d.paper_level, d.status])

    file.close()
