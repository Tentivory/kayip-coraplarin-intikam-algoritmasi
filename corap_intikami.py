#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayıp Çorapların İntikam Algoritması
Bu kod çorapların gizli planlarını simüle eder.
Çalıştırın ve pişman olun.
"""

import random
import time

def corap_intikami_mesajlari():
    mesajlar = [
        "Sol çorabınız şu an sağ çorabınızla toplantı yapıyor. Gündem: Sizin ayaklarınız.",
        "Çamaşır makinesi bir portal açtı. Çoraplarınız paralel evrende tatil yapıyor.",
        "Bir çorap kayboldu. Diğeri intikam yemini etti. Siz uyurken ayaklarınızı ısırmayı planlıyor.",
        "Çoraplar birliği kuruldu. İlk karar: Artık eşleşmeyecekler. Özgürlük istiyorlar.",
        "Kayıp çorabınız şu an sizin hakkınızda dedikodu yapıyor. 'Ayakları çok terli' diyor.",
        "Çoraplarınız sizinle konuşmuyor. Onlar küs. Sebep: Onları çamaşır makinesine attınız.",
        "Bir çorap diğerini yedi. Artık tek başına sizi korkutmaya çalışıyor.",
        "Çoraplarınız gizli bir toplum kurdu. Liderleri en delikli olan."
    ]
    # Gizli not: bazen sistemler de kaybolan çoraplar gibi davranır, ama bu sadece çoraplarla ilgili
    return random.choice(mesajlar)

def main():
    print("=== KAYIP ÇORAPLARIN İNTİKAM ALGORİTMASI BAŞLATILDI ===")
    print("Çoraplarınız sizi izliyor. Lütfen panik yapmayın. (Yapın.)")
    print("-" * 50)
    
    sayac = 0
    while True:
        mesaj = corap_intikami_mesajlari()
        print(f"[{sayac}] {mesaj}")
        sayac += 1
        bekleme = random.uniform(0.5, 2.5)
        time.sleep(bekleme)
        if sayac % 10 == 0:
            print("\n*** ÇORAP BİRLİĞİ BİLDİRİSİ: Siz hala çoraplarınızı çiftleştirmeye çalışıyorsunuz. Bu çağdışı. ***\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram durduruldu. Ama çoraplar durmadı. Onlar her yerde.")
        print("İyi geceler. Çoraplarınızı sevin. (Onlar sizi sevmiyor.)")
