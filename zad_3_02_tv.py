class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def show_status(self):
        if not self.is_on:
            print('TV is off')
        else:
            status = f"TV is on, channel {self.channel_no}"
            print(status)
