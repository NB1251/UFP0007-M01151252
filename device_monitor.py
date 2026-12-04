class Device:
    # Parent class for all campus devices

    def __init__(self, device_id, name, location):
        self.__device_id = device_id
        self.__name = name
        self.__location = location

    
    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_location(self):
        return self.__location

    
    def set_name(self, new_name):
        if isinstance(new_name, str) and new_name.strip():
            self.__name = new_name.strip()
            return True
        return False

    
    def set_location(self, new_location):
        if isinstance(new_location, str) and new_location.strip():
            self.__location = new_location.strip()
            return True
        return False

    # Display device information
    def display_info(self):
        return (
            f"Device ID: {self.__device_id}\n"
            f"Name: {self.__name}\n"
            f"Location: {self.__location}"
        )



#Child class sensor

class Sensor(Device):
    def __init__(self, device_id, name, location, temperature):
        super().__init__(device_id, name, location)
        self.temperature = temperature

    def set_temperature(self, temperature):
        if isinstance(temperature, (int, float)):
            self.temperature = temperature
            return True
        return False

    def check_status(self):
        if self.temperature > 40:
            return "Warning: High temperature detected!"
        return "Sensor is working properly."

    def display_info(self):
        return (
            super().display_info() +
            f"\nTemperature: {self.temperature}°C\n"
            f"{self.check_status()}"
        )



#Child class computer

class Computer(Device):
    def __init__(self, device_id, name, location, status):
        super().__init__(device_id, name, location)
        self.status = status

    def set_status(self, status):
        if status in ["On", "Off", "Maintenance"]:
            self.status = status
            return True
        return False

    def check_status(self):
        if self.status == "Maintenance":
            return "Warning: Computer requires servicing!"
        return "Computer is operating normally."

    def display_info(self):
        return (
            super().display_info() +
            f"\nOperating Status: {self.status}\n"
            f"{self.check_status()}"
        )



# Child class Printer

class Printer(Device):
    def __init__(self, device_id, name, location, paper_level, status):
        super().__init__(device_id, name, location)
        self.paper_level = paper_level
        self.status = status

    def set_paper_level(self, paper_level):
        if isinstance(paper_level, int) and 0 <= paper_level <= 100:
            self.paper_level = paper_level
            return True
        return False

    def set_status(self, status):
        if status in ["Ready", "Printing", "Offline", "Maintenance"]:
            self.status = status
            return True
        return False

    def check_status(self):
        if self.status == "Maintenance":
            return "Warning: Printer requires servicing!"
        elif self.status == "Offline":
            return "Warning: Printer is offline!"
        elif self.paper_level == 0:
            return "Warning: Printer is out of paper!"
        return "Printer is working properly."

    def display_info(self):
        return (
            super().display_info() +
            f"\nPaper Level: {self.paper_level}%\n"
            f"Operating Status: {self.status}\n"
            f"{self.check_status()}"
        )



