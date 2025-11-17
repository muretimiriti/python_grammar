def display_menu():
    """Display the main menu options to the user."""
    print('Please select the process you wish to perform')
    print('1: Enter evaluation points and comments')
    print('2: Check the results so far.')
    print('3: Terminate')


def get_menu_choice():
    """Get and validate the user's menu choice (1-3)."""
    while True:
        choice = input()
        if choice.isdecimal():
            choice = int(choice)
            if 1 <= choice <= 3:
                return choice
            else:
                print('Please enter 1 to 3')
        else:
            print('Please enter 1 to 3')


def get_evaluation_rating():
    """Get and validate the evaluation rating (1-5)."""
    while True:
        print('Please enter a rating on a scale of 1 to 5')
        rating = input()
        if rating.isdecimal():
            rating = int(rating)
            if 1 <= rating <= 5:
                return rating
            else:
                print('Please enter a value between 1 and 5')
        else:
            print('Please enter a value between 1 and 5')


def enter_evaluation_points_and_comments():
    """Process for entering evaluation points and comments."""
    rating = get_evaluation_rating()
    print('Enter your comments')
    comment = input()
    post = f'point: {rating} comment: {comment}'
    with open("data.txt", 'a') as file_pc:
        file_pc.write(f'{post}\n')
    print('Evaluation saved successfully!')


def check_results_so_far():
    """Display all results that have been entered so far."""
    print('Results to date')
    try:
        with open("data.txt", "r") as read_file:
            content = read_file.read()
            if content.strip():
                print(content)
            else:
                print("No data available yet.")
    except FileNotFoundError:
        print("No data available yet.")


def terminate_process():
    """Terminate the application."""
    print('Termination.')
    return True  # Signal to exit the main loop


def main():
    """Main program loop that handles user interactions."""
    while True:
        display_menu()
        choice = get_menu_choice()
        
        if choice == 1:
            enter_evaluation_points_and_comments()
        elif choice == 2:
            check_results_so_far()
        elif choice == 3:
            if terminate_process():
                break


if __name__ == "__main__":
    main()
