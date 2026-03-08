 Ses İşaretlerinde VAD ve Sesli/Sessiz (Voiced/Unvoiced) Analizi

Bu proje, **BIL216 İşaretler ve Sistemler** dersi kapsamında geliştirilmiştir. Amacı, bir ses kaydındaki konuşma bölgelerini sessizlikten ayırmak (Voice Activity Detection) 
ve konuşma bölgelerini sesli (voiced) veya sessiz (unvoiced) olarak sınıflandırmaktır.


Dinamik Eşikleme (VAD): Kaydın ilk 150ms'lik bölümünden gürültü tahmini yaparak konuşma bölgelerini belirler.
Voiced/Unvoiced Ayrımı: Enerji ve Sıfır Geçiş Oranı (ZCR) parametrelerini kullanarak harf karakteristiğini analiz eder.
Görselleştirme: Orijinal sinyal, Enerji ve ZCR grafiklerini maskelenmiş şekilde sunar.
Sıkıştırma: Sessizliklerin atılmasıyla elde edilen veri tasarrufunu raporlar.
