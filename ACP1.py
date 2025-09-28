num = float(input("Enter a decimal number: "))
n = int(num)
fraction = num - n
binary = ""
while n > 0:
    bit = n % 2
    for j in range(1):
        binary = str(bit) + binary
    n //= 2
binary_fraction = ""
count = 0
while fraction > 0 and count < 10:
    fraction *= 2
    f_bit = int(fraction)
    for k in range(1):
        binary_fraction += str(f_bit)
    fraction -= f_bit
    count += 1
if binary_fraction:
    print("Binary number:", binary + "." + binary_fraction)
else:
    print("Binary number:", binary)