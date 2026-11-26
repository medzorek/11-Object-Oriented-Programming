from zad_4_05_thermometer import Thermometer


def main():
    thermometer = Thermometer()
    thermometer.turn_on()
    thermometer.measure()
    thermometer.display_temperature()
    thermometer.turn_off()


if __name__ == '__main__':
    main()
