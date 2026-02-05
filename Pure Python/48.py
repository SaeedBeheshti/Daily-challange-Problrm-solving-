def reverse_string_words(str):
     words=str.split(" ")
     reversed_words=words[::-1]
     return " ".join(reversed_words)
print(reverse_string_words("Hello World from OpenAI"))  