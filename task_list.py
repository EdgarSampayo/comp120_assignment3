def main():
    tasks = []

    while True:
        print('\n1. Add a task\n2. View tasks\n3. Exit')
        choice = input('Choose an option: ').strip()

        if choice == '1':
            name = input('Task name: ').strip()
            if name:
                tasks.append(name)
                print('Task added.')
            else:
                print('Please enter a task name.')
        elif choice == '2':
            if not tasks:
                print('Your task list is empty.')
            for number, task in enumerate(tasks, start=1):
                print(f'{number}. {task}')
        elif choice == '3':
            break
        else:
            print('Please choose 1, 2, or 3.')


if __name__ == '__main__':
    main()
