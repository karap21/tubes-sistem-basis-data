import os
import django
import random
from django.contrib.auth.hashers import make_password

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gru_backend.settings')
django.setup()

from minion_app.models import User, Departemen

def run():
    print("=== MULAI GENERATE DATA (4 ROLE) ===")
    
    User.objects.all().delete()
    Departemen.objects.all().delete()

    deps = [Departemen.objects.create(nama=n) for n in ['Lab Senjata', 'Dapur Pisang', 'Roket', 'Keamanan', 'Pijat Gru']]
    daftar_misi = ['Mencuri Bulan', 'Beli Unicorn', 'Jaga Rumah', 'Masak Pisang', 'Lawan El Macho', 'Servis Mobil']

    pw = make_password("1") 
    
    User.objects.create(username="Gru", nip=1, password=pw, role='GRU', first_name="Gru", gaji=999999999, misi="Menguasai Dunia")
    
    User.objects.create(username="Dr. Nefario", nip=2, password=pw, role='NEFARIO', first_name="Dr. Nefario", gaji=50000000, misi="Membuat Senjata")

    User.objects.create(username="Kevin", nip=3, password=pw, role='LEADER', first_name="Kevin", gaji=5000, misi="Memimpin Minion")
    User.objects.create(username="Stuart", nip=4, password=pw, role='LEADER', first_name="Stuart", gaji=5000, misi="Main Gitar")

    TARGET = 700000
    BATCH = 5000
    
    nama_minion = ["Dave", "Bob", "Jerry", "Carl", "Phil", "Tim", "Mark", "Jorge", "Jon", "Steve"]
    batch_data = []
    
    print(f"Sedang merekrut {TARGET} Minion...")
    
    for i in range(TARGET):
        nip = 1000 + i
        nama_asli = random.choice(nama_minion)
        username = f"{nama_asli}_{nip}" 
        
        u = User(
            username=username, 
            nip=nip, 
            password=pw,
            role='MINION', 
            first_name=nama_asli,
            gaji=random.randint(50, 2000),
            departemen=random.choice(deps),
            status_kerja='BEKERJA',
            misi=random.choice(daftar_misi)
        )
        batch_data.append(u)

        if len(batch_data) >= BATCH:
            User.objects.bulk_create(batch_data)
            batch_data = []
            print(f"--> {i+1} Minion siap...")

    if batch_data:
        User.objects.bulk_create(batch_data)
    
    print("\n=== DATA SELESAI! ===")

if __name__ == '__main__':
    run()