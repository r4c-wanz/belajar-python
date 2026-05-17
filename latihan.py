def make_line(content):
    return "-" * (len(content) + 2)

content = "Data Diri"

namaLengkap = str(input("Masukan nama lengkap : "))
kelas = str(input("Masukan kelas : "))
jurusan = str(input("Masukan jurusan : "))
tempat = str(input("Masukan tempat/tanggal lahir : "))
nomorTelepon = int(input("Masukan nomor telepon : "))
citaCita = str(input("Masukan cita-cita : "))

print("\n")
print(f"{make_line(content)} {content} {make_line(content)}")
print("Nama Lengkap : ", namaLengkap)
print("Kelas : ", kelas)
print("Jurusan : ", jurusan)
print("Tempat/Tgl lahir : ", tempat)
print("Nomor telepon : ", nomorTelepon)
print("Cita - cita : ", citaCita)
print(f"{make_line(content)}")