# Palindrome Generator(Alphanumeric)

# a word, phrase, or sentence that reads the same backwards and fowards.
# In palindrome, there is a pattern, which repeats..
# example; 1221, non, orro, 3553, etc....

alpha_num = input("Enter a word or number: ")

def Palindrome_gen():
 reverse = alpha_num[::-1] # start,stop,step slice bracket.
 final_str = alpha_num+" "+reverse
 print(final_str)

Palindrome_gen()



