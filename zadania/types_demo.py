def count_words(text: str) -> int:
    return len(text.split())

#count_words(123) - bad usage: TypeError
test = count_words("Hello world!") #good usage
print(test)