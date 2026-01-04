from django.db import models
from django.contrib.auth.models import AbstractUser

class Departemen(models.Model):
    nama = models.CharField(max_length=50)
    def __str__(self): return self.nama

class User(AbstractUser):
    ROLE_CHOICES = (
        ('GRU', 'Gru (Super Admin)'),
        ('NEFARIO', 'Dr. Nefario (Manager)'),
        ('LEADER', 'Shift Leader (Kevin/Stuart)'),
        ('MINION', 'Minion (Worker)'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='MINION')
    nip = models.BigIntegerField(unique=True, verbose_name="ID Login")
    gaji = models.DecimalField(max_digits=15, decimal_places=0, default=0)
    misi = models.CharField(max_length=200, default="Menunggu Perintah", verbose_name="Misi Saat Ini")

    STATUS_CHOICES = (('BEKERJA', 'Bekerja'), ('LIBUR', 'Libur'), ('DIPECAT', 'Dipecat'))
    
    status_kerja = models.CharField(max_length=10, choices=STATUS_CHOICES, default='BEKERJA')
    departemen = models.ForeignKey(Departemen, on_delete=models.SET_NULL, null=True, blank=True)

    USERNAME_FIELD = 'nip'
    REQUIRED_FIELDS = ['username']