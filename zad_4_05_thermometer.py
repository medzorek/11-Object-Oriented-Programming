import random


class Thermometer:
    def __init__(self):
        self.is_on = False
        self.temperature = None

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def measure(self):
        if self.is_on:
            self.temperature = random.randint(340, 420) / 10
        else:
            print('Thermometer is off.')

    def display_temperature(self):
        if not self.is_on or self.temperature is None:
            print('No measurement available.')
            return
        message = f'Temperature: {self.temperature:.1f}C'
        if self.temperature >= 37:
            message += ' (fever)'
        print(message)
        if self.temperature >= 41:
            print('CRITICAL TEMPERATURE!!')
