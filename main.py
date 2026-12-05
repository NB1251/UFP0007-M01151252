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

# Load devices from file
def load_devices():

    if os.path.exists("devices.txt"):

        file = open("devices.txt", "r")
        reader = csv.reader(file)

        for row in reader:

            try:
                if row[0] == "Sensor":
                    d = Sensor(row[1], row[2], row[3],
                               float(row[4]))

                elif row[0] == "Computer":
                    d = Computer(row[1], row[2], row[3],
                                 row[4])

                elif row[0] == "Printer":
                    d = Printer(row[1], row[2], row[3],
                                int(row[4]), row[5])

                else:
                    continue

                devices.append(d)

            except (ValueError, IndexError):
                print("Invalid data found in file.")

        file.close()