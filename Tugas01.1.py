from datetime import datetime, timedelta


class Users:
    def __init__(self, id, nama, alamat, telepon, email, jenis, password):
        self.id = id
        self.nama = nama
        self.alamat = alamat
        self.telepon = telepon
        self.email = email
        self.jenis = jenis 
        self.password = password

    def info(self):
        return f"{self.nama} ({self.jenis})"


class Kategori:
    def __init__(self, id, nama, deskripsi):
        self.id = id
        self.nama = nama
        self.deskripsi = deskripsi

    def info(self):
        return f"{self.nama} - {self.deskripsi}"


class Buku:
    def __init__(self, id, judul, penulis, penerbit, tahun, isbn, jumlah, kategori):
        self.id = id
        self.judul = judul
        self.penulis = penulis
        self.penerbit = penerbit
        self.tahun = tahun
        self.isbn = isbn
        self.jumlah = jumlah
        self.kategori = kategori

    def tersedia(self):
        return self.jumlah > 0

    def kurangi_stok(self):
        if self.tersedia():
            self.jumlah -= 1
            return True
        return False

    def tambah_stok(self):
        self.jumlah += 1


class Pinjam:
    def __init__(self, id, user, buku):
        self.id = id
        self.user = user
        self.buku = buku
        self.tgl_pinjam = datetime.now()
        self.tgl_kembali = None
        self.status = "pinjam"

    def selesai(self):
        self.tgl_kembali = datetime.now()
        self.status = "kembali"


class Pengembalian:
    DENDA_PER_HARI = 2000

    def __init__(self, id, pinjam):
        self.id = id
        self.pinjam = pinjam
        self.tgl_kembali = datetime.now()
        self.denda = self.hitung_denda()

    def hitung_denda(self):
        selisih = (self.tgl_kembali - self.pinjam.tgl_pinjam).days
        if selisih > 7:
            return (selisih - 7) * self.DENDA_PER_HARI
        return 0

kat1 = Kategori(1, "Pemrograman", "Buku tentang coding")


buku1 = Buku(1, "Python Dasar", "Andi", "Informatika", 2023, "123456", 3, kat1)


user1 = Users(1, "Gilang", "Pekanbaru", "08123", "gilang@mail.com", "member", "123")



if buku1.kurangi_stok():
    pinjam1 = Pinjam(1, user1, buku1)
    print("Buku berhasil dipinjam")



pinjam1.tgl_pinjam -= timedelta(days=10)

pinjam1.selesai()
buku1.tambah_stok()

kembali1 = Pengembalian(1, pinjam1)

print("Denda:", kembali1.denda)
