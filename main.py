from textblob import TextBlob
print("Welcome to the Ai mood detector")
name = input("Enter your name: ")
print(f"Hello, {name}! How are you feeling today?")
print("Type 'exit' to quit the program.")

while True:
    sentence = input("Enter a sentence describing your mood: ")
    if sentence.lower() == 'exit':
        print("Goodbye! Take care.")
        break
    blob = TextBlob(sentence)
    sentiment = blob.sentiment.polarity
    if sentiment > 0:
        print("You seem to be in a good mood! 😊")
    elif sentiment < 0:
        print("You seem to be feeling down. 😞")
    else:
        print("You seem to be feeling neutral. 😐")

