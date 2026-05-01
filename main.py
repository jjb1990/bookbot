from stats import get_book_word_count, char_count

def main():
	get_book_word_count(get_book_text('frankenstein.txt'))
	final_char_count = char_count(get_book_text('frankenstein.txt'))
	for x in final_char_count:
		print(f'\'{x}\': {final_char_count[x]}')



def get_book_text(book):

	with open('/home/jbhacks/workspace/jbhacks/bookbot/books/'+ book) as f:
		read_data = f.read()
	return read_data
	


main()

