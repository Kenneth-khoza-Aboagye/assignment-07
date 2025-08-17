def word_menu():
    print("would you like to know the amount words, characters and sentences are in your text" )
    print("1: characters only ")
    print("2: words only")
    print("3: sentence only")
    print("4: all together")
    print("5: EXIT")

def words_handler(choice):
    if choice == '1':
        text = input("enter any text here: ")
        characters = len(text)
        print(f"number of characters are: {characters}")
    elif choice == '2':
        text = input("enter any text here: ")
        words = len(text.split())
        print(f"number of words are: {words}")
    elif choice == '3':
        text = input("enter any text here: ")
        import re
        sentence = len(re.split(r'[,.!?]', text)) - 1
        print(f"number of sentencs are: {sentence}")
    elif choice == '4':
        text = input("enter any text here: ")
        characters = len(text)
        words = len(text.split())
        import re
        sentence = len(re.split(r'[,.!?]', text)) - 1
        print("character", characters)
        print("words", words)
        print("sentence", sentence)
    elif choice == '5':
        print("CLOSED")
        return False
    else:
        print("INVALID CHOICE, PLEASE TRY AGAING")
        return True
running = True
while running:
    word_menu()
    user_input = input("enter your choice: ")
    running = words_handler(user_input)