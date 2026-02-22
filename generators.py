#example 1
# what is iterator?
# An iterator is an object that allows you to traverse through all the elements of a collection, it doesnt save the entire collection in memory, it generates the next value on the fly when you ask for it.
# how to create an iterator?
my_list=[11,22,33,44,55 ]
my_iterator=iter(my_list)
print(next(my_iterator))

#example 2
def simple_gen():
    yield 1
    yield 2
    yield 3

for value in simple_gen():
    print(value)
#example 3
def large_sequence(n):
    for i in range(n):
        yield i

#we do not create a list of 1 million numbers, we just create a generator that will produce the next number when we ask for it.
gen = large_sequence(1000000)
print(next(gen))  
print(next(gen)) 

#example 4
#we can also use generators to create infinite sequences, like the Fibonacci sequence.
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

gen = fibonacci()
for _ in range(5):
    print(next(gen)) 
#example 5
total = sum(x * x for x in range(10))
print(total)