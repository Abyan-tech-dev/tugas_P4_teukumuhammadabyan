# Program FizzBuzz 1-100
print("- Program FizzBuzz 1-100 -\n")

def fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

# bagian 1 cetak FizzBuzz 1-100
for i in range(1, 101):
    print(fizzbuzz(i))

# bagian 2 interaktif ngecek angka
while True:
    x = input("Masukkan angka untuk dicek (atau ketik 'exit' untuk keluar): ")
    if x.lower() == "exit":
        print("Program selesai.")
        break
    if x.isdigit():
        x = int(x)
        print(f"Hasil untuk {x} adalah: {fizzbuzz(x)}")
    else:
        print("Input tidak valid, silakan masukkan angka atau 'exit'.")