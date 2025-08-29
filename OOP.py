
# Base class 
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived class 
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera):
        # call the parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.camera = camera
    
    # method to take a photo
    def take_photo(self):
        return f"{self.device_info()} is taking a photo with {self.camera}MP camera 📸"
    
    # method to install an app
    def install_app(self, app_name):
        return f"{app_name} installed on {self.device_info()}"

# create objects of the Smartphone class
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", 108)
phone2 = Smartphone("Apple", "iPhone 15", "128GB", 48)

# use the methods
print(phone1.take_photo())
print(phone2.install_app("WhatsApp"))
