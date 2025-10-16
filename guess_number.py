import random

def guess_number():
    number = random.randint(1, 100)
    print("1-100 arası bir sayı tuttum!")
    
    while True:
        guess = int(input("Tahmininiz: "))
        if guess == number:
            print("Tebrikler, doğru tahmin!")
            break
        elif guess < number:
            print("Daha büyük bir sayı girin.")
        else:
            print("Daha küçük bir sayı girin.")

guess_number()
