# 1
words17 = ["hello", "123", "world", "456"]
result17 = [word for word in words17 if word.isalpha()]
print("17:", result17)


# 2
result18 = [x for x in range(1, 21) if x % 3 == 1]
print("18:", result18)


# 3
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

result19 = [x for x in range(1, 51) if is_prime(x)]
print("19:", result19)


# 4
numbers20 = [1, 2, 3, 4, 5]
result20 = ["even" if x % 2 == 0 else "odd" for x in numbers20]
print("20:", result20)  


# 5
matritsa = [[1, 2], [3, 4], [5, 6]]
tekis = [element for qator in matritsa for element in qator]
print(tekis)  
