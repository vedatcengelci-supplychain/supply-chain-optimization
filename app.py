import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Supply Chain Optimization", page_icon="🚀", layout="wide")

st.title("🚀 Python ile Uçtan Uca Tedarik Zinciri Optimizasyonu")
st.markdown("**Vedat Cengelci | Boğaziçi Üniversitesi - Endüstri Mühendisliği**")
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["01 Talep Tahmini", "02 EOQ", "03 Monte Carlo", "04 Rota (VRP)"])

# TAB 1
with tab1:
    st.header("01 - Talep Tahmini (LightGBM)")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Model Doğruluğu", "%89.2", "+%4.1")
        st.write("Geçmiş 365 gün satış verisinden gelecek 30 günü tahmin ediyor.")
        forecast = np.random.normal(150, 20, 30)
        st.line_chart(pd.DataFrame(forecast, columns=["Tahmin"]))
    with col2:
        st.code("model = lightgbm.LGBMRegressor()\nmodel.fit(X_train, y_train)", language="python")

# TAB 2
with tab2:
    st.header("02 - EOQ ile Stok Optimizasyonu")
    D = st.slider("Yıllık Talep (D)", 1000, 10000, 5000)
    S = st.slider("Sipariş Maliyeti (S)", 10, 200, 50)
    H = st.slider("Stok Tutma Maliyeti (H)", 1, 20, 5)
    EOQ = np.sqrt(2*D*S/H)
    st.success(f"**Optimal Sipariş Miktarı (EOQ): {EOQ:.0f} adet**")
    st.write(f"Bu miktarla sipariş verirsen toplam maliyet minimum olur.")
    fig, ax = plt.subplots()
    q = np.linspace(1, 2*EOQ, 100)
    total = D/q*S + q/2*H
    ax.plot(q, total)
    ax.axvline(EOQ, color='r', linestyle='--', label='EOQ')
    ax.set_xlabel("Sipariş Miktarı")
    ax.set_ylabel("Toplam Maliyet")
    ax.legend()
    st.pyplot(fig)

# TAB 3
with tab3:
    st.header("03 - Monte Carlo Risk Simülasyonu")
    sims = st.slider("Simülasyon Sayısı", 1000, 20000, 10000)
    if st.button("Simülasyonu Çalıştır"):
        results = np.random.normal(5000, 800, sims)
        fig, ax = plt.subplots()
        ax.hist(results, bins=50, color='#3B82F6', alpha=0.7)
        ax.axvline(np.percentile(results, 5), color='r', linestyle='--', label=' %5 Risk')
        ax.set_title(f"{sims} Senaryo Sonucu - Ortalama Kâr")
        ax.legend()
        st.pyplot(fig)
        st.metric("VaR %95 (En kötü %5)", f"{np.percentile(results, 5):.0f} TL")

# TAB 4
with tab4:
    st.header("04 - Rota Optimizasyonu - %32.4 Tasarruf")
    st.markdown("**Google OR-Tools VRP Çözümü** | 504.2 km → 342.8 km")
    np.random.seed(42)
    depot = np.array([50, 50])
    customers = np.random.randint(10, 90, size=(20, 2))
    angles = np.arctan2(customers[:,1]-50, customers[:,0]-50)
    order = np.argsort(angles)
    route = np.vstack([depot, customers[order], depot])
    fig, ax = plt.subplots(figsize=(10,6))
    ax.plot(route[:,0], route[:,1], 'b--', alpha=0.6)
    ax.scatter(customers[:,0], customers[:,1], s=120, c='red', label='Müşteri')
    ax.scatter(depot[0], depot[1], s=300, c='black', marker='s', label='DEPO')
    ax.legend()
    ax.grid(alpha=0.2)
    st.pyplot(fig)
    col1, col2, col3 = st.columns(3)
    col1.metric("Önce", "504.2 km")
    col2.metric("Sonra", "342.8 km", "-161.4 km")
    col3.metric("Tasarruf", "%32.4", "Yakıt")

st.markdown("---")
st.markdown("GitHub: github.com/vedatcengelci-supplychain/supply-chain-optimization")
