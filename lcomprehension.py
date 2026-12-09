import math

square = [x**2 for x in range(1,11)]
print(square) 

even_numbers = [x for x in range(1,11) if x % 2 == 0]
print(even_numbers) 

names = ["an", "binh", "chi", "duy"]
upper_name = [x.upper() for x in names]
print(upper_name)

words = ["python", "java", "c", "javascript"]
len_words = [len(x) for x in words]
print(len_words) 

numbers1 = [-5, 3, 0, -1, 8, -9, 12]
positive_numbers = [x for x in numbers1 if x > 0]
print(positive_numbers)

numbers3 = [ x for x in range(1,31) if x % 3 == 0]
print(numbers3)

numbers4 = [1,2,3,4,5]
numbersnew = ["le" if x % 2 != 0 else "chan" for x in numbers4]

names1 = ["An", "Binh", "Chi"]
ages = [18, 20, 19]
new3 = [(x,y) for x,y in zip(names1,ages)] 
print(new3)

sentence = "list comprehension is easy"
sentencenew = [ x for x in sentence if x in "aeoiu"]

list_numbers =[(x,y) for x in range(1,4) for y in range(1,4)]
print(list_numbers)