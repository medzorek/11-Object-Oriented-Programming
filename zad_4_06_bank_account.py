from decimal import Decimal


class BankAccount:
    def __init__(self, number):
        digits = number.replace(' ', '')
        if len(digits) != 26 or not digits.isdigit():
            raise ValueError('Account number must have 26 digits.')
        self.number = digits[:2] + ' ' + ' '.join(digits[i:i+4] for i in range(2, 26, 4))
        self.balance = Decimal('0.00')

    def deposit(self, amount):
        amount = Decimal(str(amount))
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        amount = Decimal(str(amount))
        if amount <= 0:
            return
        if amount > self.balance:
            print('Insufficient funds on the account')
        else:
            self.balance -= amount

    def show_balance(self):
        print(f'Bank Account No: {self.number}')
        print('Balance: PLN ' + f'{self.balance:.2f}'.replace('.', ','))


def main():
    account = BankAccount('12 3456 5555 9090 1111 0000 7722')
    account.show_balance()
    account.deposit(25.30)
    account.show_balance()
    account.withdraw(31.70)
    account.show_balance()
    account.withdraw(14)
    account.show_balance()


if __name__ == '__main__':
    main()
