# Multithreading

# 1

from threading import Thread

def digit_sum(n):
    total = 0
    while n > 0:
        total  += n % 10
        n //= 10
    return total

def worker(num):
    result = digit_sum(num)
    print(num, '-', result)

numbers = [108, 234, 567, 999]
thread = []

for i in numbers:
    t = Thread(target=worker, args=(i,))
    thread.append(t)
    t.start()

for t in thread:
    t.join()

# 2

from threading import Thread

def convert_time(seconds):
    original = seconds

    kun = seconds // 86400
    seconds = seconds % 86400

    soat = seconds // 3600
    seconds = seconds % 3600

    minut = seconds // 60
    sekund = seconds % 60
    print(f"{original} sekund -> {kun} kun, {soat} soat, {minut} miunt, {sekund} sekund")

seconds_list = [91000, 5000, 200000]
thread = []

for s in seconds_list:
    thr = Thread(target=convert_time, args=(s,))
    thread.append(thr)
    thr.start()

for i in thread:
    i.join()


# 3

from threading import Thread
resurs = []
def capitalize_name(name):
    res = name.capitalize()
    resurs.append(res)


names = ["lobar", "shaxlo", "davron"]
thread = []

for name in names:
    thr = Thread(target=capitalize_name, args=(name,))
    thread.append(thr)
    thr.start()

for i in thread:
    i.join()

print(f"Name -> {resurs}")

# 4

from threading import Thread 

resurs = []

def sort_numbers(num):
    if num > 75:
        resurs.append(num)
    
scores = [66, 90, 68, 59, 76, 60, 88, 74, 81, 65]
threads = []


for num in scores:
    thr = Thread(target=sort_numbers, args=(num,))
    threads.append(thr)
    thr.start()

for i in threads:
    i.join()

print(f"Scores -> {resurs}")

# 5

from threading import Thread

resurs = []

def only_palindrom(word):
    if word == word[::-1]:
        resurs.append(word)

words = ["anna", "olma", "level", "kitob", "madam"]
thread = []

for word in words:
    thr = Thread(target=only_palindrom, args=(word,))
    thread.append(thr)
    thr.start()

for i in thread:
    i.join()

print(f"Palindrom -> {resurs}")

# 6

from threading import Thread

resurs = []

def replace_e(text):
    i = 0
    temp = ""

    while i < len(text):
        if text[i] == "e":
            temp += "3"
        else:
            temp += text[i]
        i += 1
    resurs.append(temp)

user_text = input("Matin kiriting: ")

thr = Thread(target=replace_e, args=(user_text,))
thr.start()
thr.join()

print(resurs[0])


# Generatorlar
# 1

def generate_number():
    for i in range(0, 10):
        yield i

for i in generate_number():
    print(i)

# 2

def generate_number():
    for i in range(1, 24):
        if i % 2 == 0:
            yield i

for i in generate_number():
    print(i)

# 3

def letter_word(text):
    for char in text:
        if char.isalpha():
            yield char

text = "Hello world"

for i in letter_word(text):
    print(i, end=" ")

# 4

def generator_numbers(num):
    i = 0

    while i <= num:
        yield i ** 2
        i += 1

for i in generator_numbers(5):
    print(i)

# 5

def even_odd_generator(num):
    for i in range(num + 1):
        if i % 2 == 0:
            yield ("even", i)
        else:
            yield ("odd", i)

for type, number in even_odd_generator(15):
    print(type, number)