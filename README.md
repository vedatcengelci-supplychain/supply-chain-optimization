🚀 **Live Demo:** https://supply-chain-optimization-exmxxpk3krrhmgnubts6mx.streamlit.app

# Python ile Uçtan Uca Tedarik Zinciri Optimizasyonu

Boğaziçi Üniversitesi Endüstri Mühendisliği kapsamında geliştirilmiş 4 aşamalı optimizasyon portfolyosu.

Bu repo, bir ürünün talep tahmininden depoya, risk analizinden son teslimat rotasına kadar tüm süreci Python ile nasıl optimize ettiğimi gösteriyor.

## 🚀 Projeler

### 01 - Talep Tahmini (Demand Forecasting)
- **Teknoloji:** LightGBM, Scikit-learn
- **Amaç:** Geçmiş satış verisinden gelecek talebi %89 doğrulukla tahmin etmek.
- **Dosya:** `01_talep_tahmini.py`

### 02 - EOQ ile Stok Optimizasyonu
- **Teknoloji:** Scipy
- **Amaç:** Toplam maliyet (sipariş + stok tutma) minimum olacak sipariş miktarını bulmak.
- **Dosya:** `02_eoq_optimizasyonu.py`

### 03 - Monte Carlo Risk Simülasyonu
- **Teknoloji:** NumPy, Matplotlib
- **Amaç:** Tedarik zincirindeki belirsizlikleri (gecikme, talep dalgalanması) 10.000 senaryo ile simüle etmek.
- **Dosya:** `03_monte_carlo_simulasyonu.py`

### 04 - Rota Optimizasyonu (Vehicle Routing Problem)
- **Teknoloji:** Google OR-Tools
- **Amaç:** 1 depo + 20 müşterili dağıtım ağında en kısa rotayı bularak %32 yakıt tasarrufu sağlamak.
- **Dosya:** `04_rota_optimizasyonu_or_tools.py`
- **Sonuç:** 504 km -> 342 km

## 🛠️ Kurulum

```bash
pip install -r requirements.txt
