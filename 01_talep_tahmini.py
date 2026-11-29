# Proje #1: Talep Tahmini - LightGBM
# Boğaziçi Üni. Tedarik Zinciri Serisi - Proje #1

import pandas as pd
import numpy as np
import lightgbm as lgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_percentage_error

# 1. Veri Simülasyonu (Gerçekte: satis_verisi.csv)
np.random.seed(42)
tarih = pd.date_range(start='2023-01-01', periods=365)
talep = np.random.normal(100, 15, 365) + np.sin(np.arange(365)/30)*20

df = pd.DataFrame({'tarih': tarih, 'talep': talep})
df['gun'] = df['tarih'].dt.day
df['ay'] = df['tarih'].dt.month
df['gun_hafta'] = df['tarih'].dt.dayofweek
df['promosyon'] = np.random.choice([0,1], 365, p=[0.8, 0.2])

# 2. Model Eğitimi
X = df[['gun', 'ay', 'gun_hafta', 'promosyon']]
y = df['talep']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = lgb.LGBMRegressor()
model.fit(X_train, y_train)

# 3. Değerlendirme
tahmin = model.predict(X_test)
mape = mean_absolute_percentage_error(y_test, tahmin)

print(f"Model Eğitildi!")
print(f"MAPE (Hata Oranı): %{mape*100:.2f}")
print(f"Gelecek 30 gün tahmini için hazır.")
