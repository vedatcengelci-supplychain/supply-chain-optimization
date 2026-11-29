# Proje #3: Monte Carlo Simülasyonu ile Stok Politikası Testi
# Boğaziçi Üniversitesi - Tedarik Zinciri Optimizasyonu Serisi

import numpy as np
import pandas as pd

# Parametreler
GUN_SAYISI = 365
ORTALAMA_TALEP = 50
STANDART_SAPMA = 10
EOQ = 300
REORDER_POINT = 150

np.random.seed(42)
stok = 895
stoksuz_gun = 0
stok_listesi = []

for gun in range(GUN_SAYISI):
    talep = max(0, int(np.random.normal(ORTALAMA_TALEP, STANDART_SAPMA)))
    stok -= talep
    if stok <= REORDER_POINT:
        stok += EOQ
    if stok < 0:
        stoksuz_gun += 1
        stok = 0
    stok_listesi.append(stok)

servis_seviyesi = (1 - stoksuz_gun / GUN_SAYISI) * 100
print(f"Simülasyon Bitti!")
print(f"Ortalama Stok: {np.mean(stok_listesi):.0f} adet")
print(f"Servis Seviyesi: %{servis_seviyesi:.0f}")
