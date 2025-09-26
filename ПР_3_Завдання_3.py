sentence = input("Введіть речення: ")
words = sentence.split()

for word in words:
    cleaned_word = word.strip('.,!?;:')
    if cleaned_word.endswith('ий'):
        print(cleaned_word)