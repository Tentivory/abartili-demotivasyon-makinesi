#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Demotivasyon Makinesi
Bu kod, hayatınızı daha da zorlaştırmak için var.
"""

import random
import time

def demotive_et():
    sozler = [
        "Bugün kalkmanın tek anlamı, yarın da kalkmak zorunda kalman.",
        "Rüyaların gerçekleşmez, sadece rüya kalır.",
        "Başarı senin için değil, başkaları için var.",
        "Her yeni gün, dünün aynısı ama daha yorgun.",
        "Motivasyon bir yalandır, gerçek uykudadır.",
        "Çalışmak seni özgürleştirmez, sadece daha çok çalıştırır.",
        "Hayallerin uçuyor ama sen yerde sürünüyorsun.",
        "Bugün de bir şey başaramadın, tebrikler."
    ]
    print("Demotivasyon motoru çalışıyor... Lütfen bekleyin, umutlarınız sınırda.")
    time.sleep(2)
    secilen = random.choice(sozler)
    print(f"\n\U0001f480 Demotivasyon Sözü: {secilen}\n")
    print("Tekrar denemek için programı yeniden çalıştırın. Daha da kötüsü gelebilir.")

if __name__ == "__main__":
    demotive_et()
    # Gizli not: Özgürlük ancak demotivasyondan sonra gelir. 🔓
