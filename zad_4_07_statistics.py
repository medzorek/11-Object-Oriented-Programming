class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self):
        self.numbers.append(float(input('Enter a number: ')))

    def show_numbers(self):
        print(' '.join(f'{number:g}' for number in self.numbers))

    def maximum(self):
        return max(self.numbers)

    def minimum(self):
        return min(self.numbers)

    def mean(self):
        return sum(self.numbers) / len(self.numbers)

    def median(self):
        numbers = sorted(self.numbers)
        middle = len(numbers) // 2
        if len(numbers) % 2 == 1:
            return numbers[middle]
        return (numbers[middle - 1] + numbers[middle]) / 2

    def show_statistics(self):
        if not self.numbers:
            print('No numbers available.')
            return
        print(f'Minimum: {self.minimum():g}')
        print(f'Maximum: {self.maximum():g}')
        print(f'Arithmetic mean: {self.mean():g}')
        print(f'Median: {self.median():g}')


def main():
    stats = Statistics()
    count = int(input('How many numbers? '))
    for i in range(count):
        stats.add_number()
    stats.show_numbers()
    stats.show_statistics()


if __name__ == '__main__':
    main()
