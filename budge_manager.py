def display_menu():
    selection = input('enter your selection: 1. add income 2. add expense 3. view expenses 4. view income 5. view balance 6. save 7. exit: ')
    return selection

expenses = {}
income = {}
selection = display_menu()

def get_valid_amount(transaction_type):
    while True:
        try:
            amount = float(input(f'Enter your {transaction_type}: $'))
            if amount < 0:
                print("Amount cannot be negative")
            else:
                return amount
        except ValueError:
            print("value must be a amount")

def record_transaction(transaction, transaction_name, amount):
    if transaction_name in transaction:
       transaction[transaction_name] += amount

    else:
        transaction[transaction_name] = amount

def display_transaction(transaction, transaction_type):
    if not transaction:
        print(f'There is no {transaction_type} recorded')

    else:
        print(f'Your {transaction_type} is:')

        for name, amount in transaction.items():
            print(f'{name}: ${amount:.2f}')

        total = sum(transaction.values())
        print(f'Your total {transaction_type} is ${total:,.2f}.')

while selection != '7':
    if selection == '1':
        inc_name = input("Enter the source of your income: ")
        inc = get_valid_amount('income')

        record_transaction(income, inc_name, inc)

        print('Income recorded successfully')
        print(f'Source: {inc_name}')
        print(f'Amount added: ${inc:,.2f}')
        print(f'Total income from {inc_name}: ${income[inc_name]:,.2f}')

        
    elif selection == '2':
        exp_name = input('Enter the name of your expense: ')
        expense = get_valid_amount('expense')

        record_transaction(expenses, exp_name, expense)

        print('Expense recorded successfully')
        print(f'Source: {exp_name}')
        print(f'Amount added: ${expense:,.2f}')
        print(f'Total expense from {exp_name}: ${expenses[exp_name]:,.2f}')

        
    elif selection == '3':
        display_transaction(expenses, 'expenses')

    elif selection == '4':
        display_transaction(income, 'income')

    elif selection == '5':
        balance = sum(income.values()) - sum(expenses.values())
        print(f'your balance is: ${balance:.2f}')

    elif selection == '6':
        with open('budget.txt', 'w') as file:
            file.write('INCOME\n')
            for name, amount in income.items():
                file.write(f'{name},{amount}\n')

            file.write('EXPENSES\n')
            for name, amount in expenses.items():
                file.write(f'{name},{amount}\n')
        print('saved!')

    else:
        print('invalid selection')
    selection = display_menu()