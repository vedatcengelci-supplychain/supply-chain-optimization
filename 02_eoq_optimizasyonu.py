# Proje #2: EOQ - Ekonomik Sipariş Miktarı Optimizasyonu
import math

# Parametreler
YILLIK_TALEP = 18000
SIPARIS_MALIYETI = 150 # TL
BIRIM_TUTMA_MALIYETI = 5 # TL/yıl

# EOQ Formülü
eoq = math.sqrt((2 * YILLIK_TALEP * SIPARIS_MALIYETI) / BIRIM_TUTMA_MALIYETI)
siparis_sayisi = YILLIK_TALEP / eoq
toplam_maliyet = (YILLIK_TALEP/eoq)*SIPARIS_MALIYETI + (eoq/2)*BIRIM_TUTMA_MALIYETI

print(f"Optimal Sipariş Miktarı (EOQ): {eoq:.0f} adet")
print(f"Yıllık Sipariş Sayısı: {siparis_sayisi:.0f}")
print(f"Toplam Yıllık Maliyet: {toplam_maliyet:.2f} TL")
