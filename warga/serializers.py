from rest_framework import serializers
from .models import Warga, Pengaduan

class WargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warga
        # Tentukan field dari model warga yang ingin kita ekspos di API
        fields = ['id', 'nik', 'nama_lengkap', 'alamat', 'no_telepon']

class PengaduanSerializer(serializers.ModelSerializer):
    nik_pelapor = serializers.CharField(write_only=True)
    pelapor = WargaSerializer(read_only=True)

    class Meta:
        model = Pengaduan
        fields = ['id', 'judul', 'deskripsi', 'status', 'tanggal_lapor', 'nik_pelapor', 'pelapor']

    def create(self, validated_data):
        nik = validated_data.pop('nik_pelapor')
        try:
            warga = Warga.objects.get(nik=nik)
        except Warga.DoesNotExist:
            raise serializers.ValidationError({"nik_pelapor": "Warga dengan NIK ini tidak ditemukan."})
        pengaduan = Pengaduan.objects.create(pelapor=warga, **validated_data)
        return pengaduan

