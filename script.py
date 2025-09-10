while True:
    try:
        n = int(input("Enter a number: "))
        if n % 2 == 0:
            print("You entered an even number. Now enjoy infinite goodbyes!")
            while True:
                print("Bye")
        else:
            print("Thanks for entering an odd number. Goodbye!")
            break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")