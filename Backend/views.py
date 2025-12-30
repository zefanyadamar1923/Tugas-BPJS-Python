import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# --- Pengganti pesertaController ---
class PesertaDetail(APIView):
    def get(self, request, nik, tglSEP):
        # 1. Tentukan URL API sumber untuk peserta
        # Sesuaikan dengan endpoint yang ada di server port 3000 Anda
        target_url = f"http://localhost:3000/api/bpjs/peserta/{nik}/{tglSEP}"
        
        try:
            # 2. Ambil data dari API eksternal
            response = requests.get(target_url, timeout=5)
            
            # Jika respon dari API sumber sukses
            if response.status_code == 200:
                data = response.json()
                return Response(data, status=status.HTTP_200_OK)
            else:
                return Response({
                    "metaData": {"code": str(response.status_code), "message": "Data peserta tidak ditemukan di server pusat"}
                }, status=response.status_code)

        except Exception as e:
            return Response({
                "metaData": {
                    "code": "500", 
                    "message": f"Gagal terhubung ke API Peserta: {str(e)}"
                }
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# --- Pengganti monitoringController ---
class MonitoringKunjungaDetail(APIView):
    def get(self, request, tglMonitor, jenisLayanan):
        # 1. Tentukan URL API tujuan (Ganti dengan URL API yang Anda tuju)
        # Contoh: Jika API lokal lain atau API BPJS asli
        target_url = f"http://localhost:3000/api/bpjs/monitoring/kunjungan/{tglMonitor}/{jenisLayanan}"
        
        try:
            # 2. Lakukan request ke API eksternal
            # Tambahkan headers jika diperlukan (misal: headers={'Authorization': 'Bearer ...'})
            response = requests.get(target_url, timeout=5)
            
            # 3. Ambil data JSON dari API tersebut
            data = response.json()
            
            # 4. Langsung kembalikan data tersebut sebagai respon
            # Tanpa filter database lokal, maka semua data dari API akan muncul
            return Response(data, status=status.HTTP_200_OK)

        except requests.exceptions.RequestException as e:
            # Jika API tujuan mati atau tidak bisa dijangkau
            return Response({
                "metaData": {
                    "code": "500",
                    "message": f"Gagal terhubung ke API sumber: {str(e)}"
                }
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# --- Pengganti rencanakontrolController ---
# --- Bagian Rencana Kontrol ---

class RencanaKontrolDetail(APIView):
    def get(self, request, tglAwal, tglAkhir, filter):
        # Sesuaikan endpoint dengan API sumber Anda
        target_url = f"http://localhost:3000/api/bpjs/rencanakontrol/{tglAwal}/{tglAkhir}/{filter}"
        
        try:
            response = requests.get(target_url, timeout=5)
            if response.status_code == 200:
                return Response(response.json(), status=status.HTTP_200_OK)
            else:
                return Response({
                    "metaData": {"code": str(response.status_code), "message": "Data tidak ditemukan"}
                }, status=response.status_code)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class RencanaKontrolNoKPDetail(APIView):
    def get(self, request, bulan, tahun, noKP, filter):
        # Sesuaikan endpoint untuk pencarian nomor kartu
        target_url = f"http://localhost:3000/api/bpjs/rencanakontrol/noKP/{bulan}/{tahun}/{noKP}/{filter}"
        
        try:
            response = requests.get(target_url, timeout=5)
            if response.status_code == 200:
                return Response(response.json(), status=status.HTTP_200_OK)
            else:
                return Response({
                    "metaData": {"code": str(response.status_code), "message": "Data nomor kartu tidak ditemukan"}
                }, status=response.status_code)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# --- Pengganti antreanController ---
class AntreanReport(APIView):
    def post(self, request):
        # Menangani data JSON yang dikirim via POST
        data_masuk = request.data
        return Response({"status": "JSON Report Diterima", "received": data_masuk}, status=status.HTTP_201_CREATED)