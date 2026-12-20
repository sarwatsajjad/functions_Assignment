# count_vowels(text) returns how many vowels (a, e, i, o, u) the text has, capital or small.

count =0
def count_vowels(text):
    for char in text.lower():
        if text in "aeiou":
            count =+ 1
            return count
    
        else:
            print("vowels not found") 
              
print(count_vowels("Bahawalpur"))             