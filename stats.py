def get_book_word_count(book_string):
	words = book_string.split()
	#print(words)
	num_words = 0
	for word in words:
		num_words += 1
	print(f'\'Found {num_words} total words\'')

def char_count(book):
	strings = book.lower()
	#print(strings)
	char_list_count = {}
	for string in strings:
		char_list_count[string] = 0
	for string in strings:
		char_list_count[string] += 1
		
	return char_list_count