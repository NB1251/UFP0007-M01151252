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


        # Add a device
def add_device():

    device_id = input("Enter device ID: ")

    # Check if ID already exists
    for d in devices:
        if d.get_device_id() == device_id:
            print("Device ID already exists.")
            return

    name = input("Enter device name: ")
    location = input("Enter device location: ")

    print("\n1. Sensor")
    print("2. Computer")
    print("3. Printer")

    choice = input("Choose device type: ")

    try:

        if choice == "1":
            temperature = float(input("Enter temperature: "))

            if temperature < -273.15:
                print("Invalid temperature.")
                return

            d = Sensor(device_id, name, location, temperature)

        elif choice == "2":
            status = input("Enter status (On/Off/Maintenance): ")

            d = Computer(device_id, name, location, status)

            if not d.set_status(status):
                print("Invalid status.")
                return

        elif choice == "3":
            paper = int(input("Enter paper level (0-100): "))

            if paper < 0 or paper > 100:
                print("Invalid paper level.")
                return

            status = input("Enter status (Ready/Printing/Offline/Maintenance): ")

            d = Printer(device_id, name, location, paper, status)

            if not d.set_status(status):
                print("Invalid status.")
                return

        else:
            print("Invalid choice.")
            return

        devices.append(d)
        save_devices()

        print("Device added successfully.")

    except ValueError:
        print("Please enter a valid value.")


# View all devices
def view_devices():

    if len(devices) == 0:
        print("No devices available.")

    else:
        for d in devices:
            print("\n-------------------")
            print(d.display_info())


# Search for a device
def search_device(device_id):

    for d in devices:

        if d.get_device_id() == device_id:
            return d

    return None


# Search menu
def search_menu():

    device_id = input("Enter device ID: ")

    d = search_device(device_id)

    if d != None:
        print(d.display_info())

    else:
        print("Device not found.")

