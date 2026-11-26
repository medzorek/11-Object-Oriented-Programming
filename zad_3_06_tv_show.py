from zad_3_06_tv import TV


def main():
    tv = TV()
    tv.show_status()
    tv.turn_on()
    tv.show_status()
    tv.show_channels()
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery', 'BBC'])
    tv.show_channels()
    tv.show_status()
    for channel in [4, 7, 9]:
        tv.set_channel(channel)
        tv.show_status()
    tv.decrease_volume()
    tv.show_status()
    for i in range(12):
        tv.increase_volume()
        tv.show_status()
    for i in range(12):
        tv.decrease_volume()
        tv.show_status()
    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
