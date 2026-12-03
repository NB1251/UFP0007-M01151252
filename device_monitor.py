class Device:
    # Parent class for all campus devices

    def __init__(self, device_id, name, location):
        self.__device_id = device_id
        self.__name = name
        self.__location = location

    # Getters
    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_location(self):
        return self.__location

    # Update device name with validation
    def set_name(self, new_name):
        if isinstance(new_name, str) and new_name.strip():
            self.__name = new_name.strip()
            return True
        return False

    # Update device location with validation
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