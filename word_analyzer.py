def analyze_words(sentence):
    word_count = 0
    words = sentence.split()
    for word in words:
        word_count = word_count + 1
    max_length = len(words[0])
    for i in range(len(words)):
        if len(words[i]) > max_length:
            max_length = len(words[i])
    return max_length, word_count

sentence = input("Enter a sentence: ")
longest_word, total_words = analyze_words(sentence)
print("Total words:", total_words)
print("Longest word length:", longest_word)
