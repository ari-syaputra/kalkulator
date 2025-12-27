angka1 = int(input("Masukkan angka pertama: "))
operasi = input("Masukkan operasi (+, -, *, /): ")
angka2 = int(input("Masukkan angka kedua: "))

if operasi == '+':
    hasil = angka1 + angka2
elif operasi == '-':
    hasil = angka1 - angka2
elif operasi == '*':
    hasil = angka1 * angka2
elif operasi == '/':

    if angka2 != 0:
        hasil = angka1 / angka2
    else:
        hasil = "Error: Pembagian dengan nol tidak diperbolehkan."

else:
    hasil = "Error: Operasi tidak valid."

print("Hasil:", hasil)