import random

def gen_random(num_count, begin, end):

    for _ in range(num_count):
        while True:
            num = random.randint(begin, end)
            if num % 2 == 0:
                yield num
                break
if __name__ == '__main__':
    print("--- Генерация 5 четных чисел от 1 до 10 ---")
    for num in gen_random(5, 1, 10):
        print(num, end=' ')
    print()
    nums = list(gen_random(10, 1, 20))
    print(f"\nСгенерированный список: {nums}")
    print(f"Все ли числа четные? {all(n % 2 == 0 for n in nums)}")