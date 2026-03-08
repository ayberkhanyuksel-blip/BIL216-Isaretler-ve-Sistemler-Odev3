import numpy as np
import librosa
import matplotlib.pyplot as plt
from scipy.ndimage import median_filter
import soundfile as sf

def odev_analiz(dosya_yolu):
    try:
        # 1. Ses Dosyasını Yükle ve Normalize Et [cite: 80-81]
        y, sr = librosa.load(dosya_yolu, sr=None)
        y = y / np.max(np.abs(y)) 

        # Parametreler: 20ms pencere, 10ms kayma (%50 örtüşme) [cite: 39-41]
        n_fft = int(0.02 * sr)    
        hop_length = int(0.01 * sr) 
        
        # 2. Enerji ve ZCR Hesaplama
        energy = librosa.feature.rms(y=y, frame_length=n_fft, hop_length=hop_length)[0]
        zcr = librosa.feature.zero_crossing_rate(y, frame_length=n_fft, hop_length=hop_length)[0]

        # 3. Dinamik Eşikleme ve VAD [cite: 44, 87]
        noise_sample_count = int(0.15 * sr / hop_length)
        noise_threshold = np.mean(energy[:noise_sample_count]) * 3 
        is_speech = energy > noise_threshold
        is_speech = median_filter(is_speech, size=5) # Yumuşatma [cite: 89-90]

        # 4. Voiced/Unvoiced Kararı [cite: 61-65]
        zcr_threshold = np.mean(zcr) * 1.5
        voiced = (is_speech) & (zcr < zcr_threshold)   
        unvoiced = (is_speech) & (zcr >= zcr_threshold) 

        # 5. Sessizliği Temizle ve Yeni Dosya Kaydet [cite: 54]
        speech_indices = np.where(is_speech)[0]
        y_cleaned = np.concatenate([y[i*hop_length : i*hop_length+hop_length] for i in speech_indices])
        sf.write('ODEV_3_TEMIZLENMIS.wav', y_cleaned, sr)

        # 6. Görselleştirme [cite: 71-74]
        plt.figure(figsize=(12, 8))
        times = np.linspace(0, len(y)/sr, len(energy))

        plt.subplot(3, 1, 1)
        plt.plot(np.linspace(0, len(y)/sr, len(y)), y, color='lightgray')
        plt.title("Ses Sinyali (Yeşil: Voiced, Sarı: Unvoiced)")
        for i in range(len(energy)):
            if voiced[i]:
                plt.axvspan(times[i], times[i]+(hop_length/sr), color='green', alpha=0.3)
            elif unvoiced[i]:
                plt.axvspan(times[i], times[i]+(hop_length/sr), color='yellow', alpha=0.3)

        plt.subplot(3, 1, 2)
        plt.plot(times, energy, label='Enerji')
        plt.axhline(y=noise_threshold, color='r', linestyle='--', label='Eşik')
        plt.legend()

        plt.subplot(3, 1, 3)
        plt.plot(times, zcr, color='purple', label='ZCR')
        plt.legend()

        plt.tight_layout()
        plt.show()

        # 7. Sıkıştırma Oranı 
        oran = (1 - (len(y_cleaned) / len(y))) * 100
        print(f"Sıkıştırma Başarısı: %{oran:.2f}")

    except Exception as e:
        print(f"Hata oluştu: {e}")

# --- KODUN ÇALIŞMASI İÇİN GEREKLİ SATIR ---
if __name__ == "__main__":
    odev_analiz('ses_kaydim.wav') # Ses dosyanın adı burada yazmalı