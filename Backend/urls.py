from django.urls import path
from . import views

urlpatterns = [
    # Peserta
    path('bpjs/peserta/<str:nik>/<str:tglSEP>/', views.PesertaDetail.as_view()),
    
    # Monitoring
    path('bpjs/monitoring/kunjungan/<str:tglMonitor>/<str:jenisLayanan>/', views.MonitoringKunjungaDetail.as_view()),
    
    # Rencana Kontrol
    path('bpjs/rencanakontrol/<str:tglAwal>/<str:tglAkhir>/<str:filter>/', views.RencanaKontrolDetail.as_view()),
    path('bpjs/rencanakontrol/noKP/<str:bulan>/<str:tahun>/<str:noKP>/<str:filter>/', views.RencanaKontrolNoKPDetail.as_view()),
    
    # Antrean (POST)
    path('bpjs/', views.AntreanReport.as_view()),
]