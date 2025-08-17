def line_counter():
    text = input("enter any text here: ")
    characters = len(text)
    words = len(text.split())
    import re
    sentence = len(re.split(r'[,.!?]', text)) - 1
    print("character", characters)
    print("words", words)
    print("sentence", sentence)
line_counter