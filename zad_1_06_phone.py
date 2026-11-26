class Phone:
    def __init__(self, model):
        self.model = model
        self.is_on = False
        self.battery = 50

    def turn_on(self):
        if self.battery > 0:
            self.is_on = True

    def turn_off(self):
        self.is_on = False

    def charge(self):
        self.battery = 100

    def show_status(self):
        print(f'Model: {self.model}, On: {self.is_on}, Battery: {self.battery}%')


phone = Phone('Samsung Galaxy')
phone.turn_on()
phone.show_status()
phone.charge()
phone.turn_off()
phone.show_status()
