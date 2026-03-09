#!/usr/bin/env python3
"""
ZFRWords - Sosyal Mühendislik Tabanlı Wordlist Üretici
Pentest / CTF / Kendi hesabını test etmek için
"""

import itertools
import os
import sys

# Renkler
class R:
    KIRMIZI = '\033[91m'
    YESIL   = '\033[92m'
    SARI    = '\033[93m'
    MAVI    = '\033[94m'
    CYAN    = '\033[96m'
    KALIN   = '\033[1m'
    SIFIRLA = '\033[0m'

BANNER = f"""
{R.CYAN}{R.KALIN}
 ███████╗███████╗██████╗ ██╗    ██╗ ██████╗ ██████╗ ██████╗ ███████╗
 ╚══███╔╝██╔════╝██╔══██╗██║    ██║██╔═══██╗██╔══██╗██╔══██╗██╔════╝
   ███╔╝ █████╗  ██████╔╝██║ █╗ ██║██║   ██║██████╔╝██║  ██║███████╗
  ███╔╝  ██╔══╝  ██╔══██╗██║███╗██║██║   ██║██╔══██╗██║  ██║╚════██║
 ███████╗██║     ██║  ██║╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝███████║
 ╚══════╝╚═╝     ╚═╝  ╚═╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚══════╝
{R.SIFIRLA}{R.SARI}        Sosyal Mühendislik Tabanlı Wordlist Üretici v1.0{R.SIFIRLA}
{R.MAVI}        Sadece yetkili olduğun sistemlerde kullan!{R.SIFIRLA}
"""

# Leet speak dönüşüm tablosu
LEET_MAP = {
    'a': ['a', '4', '@'],
    'b': ['b', '8'],
    'e': ['e', '3'],
    'g': ['g', '9'],
    'i': ['i', '1', '!'],
    'l': ['l', '1'],
    'o': ['o', '0'],
    's': ['s', '5', '$'],
    't': ['t', '7'],
    'z': ['z', '2'],
}

# Yaygın ekler
SON_EKLER_SAYI   = ['1', '12', '123', '1234', '12345', '0', '00', '01', '07', '99', '2023', '2024', '2025']
SON_EKLER_OZEL   = ['!', '!!', '.', '*', '#', '@', '?', '_']
ON_EKLER         = ['', '!', '_', '.', '123', '1']
YILLAR           = [str(y) for y in range(1960, 2026)]
YILLAR_KISA      = [str(y)[2:] for y in range(1960, 2026)]


def sor(soru, zorunlu=False):
    """Kullanıcıya soru sor, boş geçilebilir"""
    while True:
        cevap = input(f"  {R.CYAN}[?]{R.SIFIRLA} {soru}: ").strip()
        if cevap or not zorunlu:
            return cevap.lower() if cevap else ""
        print(f"  {R.KIRMIZI}[!] Bu alan zorunlu!{R.SIFIRLA}")


def evet_mi(soru):
    cevap = input(f"  {R.SARI}[?]{R.SIFIRLA} {soru} {R.KALIN}(e/h){R.SIFIRLA}: ").strip().lower()
    return cevap in ['e', 'evet', 'y', 'yes']


def bilgi_topla():
    """Hedef hakkında bilgi topla"""
    print(f"\n{R.KALIN}{R.MAVI}{'='*55}")
    print("  HEDEF KİŞİ BİLGİLERİ")
    print(f"{'='*55}{R.SIFIRLA}")
    print(f"  {R.SARI}(Bilmiyorsan Enter'a bas, atlanır){R.SIFIRLA}\n")

    b = {}

    print(f"  {R.KALIN}── Temel Bilgiler ──{R.SIFIRLA}")
    b['ad']         = sor("Adı")
    b['soyad']      = sor("Soyadı")
    b['lakap']      = sor("Lakabı / Kullanıcı adı (nickname)")
    b['dogum_gun']  = sor("Doğum günü (GG formatında, örn: 05)")
    b['dogum_ay']   = sor("Doğum ayı (AA formatında, örn: 03)")
    b['dogum_yil']  = sor("Doğum yılı (YYYY formatında, örn: 1995)")

    print(f"\n  {R.KALIN}── İlgi Alanları ──{R.SIFIRLA}")
    b['sevgili_ad'] = sor("Sevgili/eş adı")
    b['cocuk_ad']   = sor("Çocuk adı")
    b['evcil_ad']   = sor("Evcil hayvan adı")
    b['takim']      = sor("Favori takım (örn: galatasaray, fenerbahce)")
    b['sehir']      = sor("Yaşadığı şehir (örn: istanbul, ankara)")
    b['sirket']     = sor("Çalıştığı şirket / okul adı")

    print(f"\n  {R.KALIN}── Ek Kelimeler ──{R.SIFIRLA}")
    ekstra_raw = sor("Başka önemli kelimeler (virgülle ayır, örn: aslan,trabzon,musti)")
    b['ekstra'] = [k.strip() for k in ekstra_raw.split(',') if k.strip()] if ekstra_raw else []

    print(f"\n  {R.KALIN}── Özelleştirme ──{R.SIFIRLA}")
    b['leet']       = evet_mi("Leet speak uygulansın mı? (a→4, i→1, e→3 ...)")
    b['buyuk']      = evet_mi("Büyük/küçük harf varyasyonları eklensin mi?")
    b['sayi_ekleri']= evet_mi("Sona sayı ekleri eklensin mi? (123, 2024 ...)")
    b['ozel_ekler'] = evet_mi("Sona özel karakter ekleri? (! . * ...)")
    b['yil_ekle']   = evet_mi("Doğum yılı/tarihi kombinasyonları üretilsin mi?")
    b['min_uzunluk']= sor("Minimum şifre uzunluğu (varsayılan: 4)")
    b['max_uzunluk']= sor("Maksimum şifre uzunluğu (varsayılan: 20)")

    b['min_uzunluk'] = int(b['min_uzunluk']) if b['min_uzunluk'].isdigit() else 4
    b['max_uzunluk'] = int(b['max_uzunluk']) if b['max_uzunluk'].isdigit() else 20

    return b


def baz_kelimeleri_uret(b):
    """Bilgilerden temel kelime listesi oluştur"""
    kelimeler = set()

    alanlar = ['ad', 'soyad', 'lakap', 'sevgili_ad', 'cocuk_ad',
               'evcil_ad', 'takim', 'sehir', 'sirket']

    ham = []
    for alan in alanlar:
        v = b.get(alan, '')
        if v:
            ham.append(v)

    ham += b.get('ekstra', [])

    for kelime in ham:
        kelimeler.add(kelime)
        kelimeler.add(kelime.capitalize())
        kelimeler.add(kelime.upper())

    return list(kelimeler), ham


def leet_varyasyonlari(kelime):
    """Kelimenin leet speak varyasyonlarını üret"""
    secenekler = []
    for harf in kelime.lower():
        if harf in LEET_MAP:
            secenekler.append(LEET_MAP[harf])
        else:
            secenekler.append([harf])

    varyasyonlar = set()
    for kombinasyon in itertools.product(*secenekler):
        varyasyonlar.add("".join(kombinasyon))
    return varyasyonlar


def buyuk_kucuk_varyasyonlari(kelime):
    """İlk harf büyük, tümü büyük, orijinal"""
    return {kelime, kelime.capitalize(), kelime.upper(), kelime.lower()}


def tarih_kombinasyonlari(b):
    """Doğum tarihi kombinasyonları üret"""
    kombinasyonlar = set()
    gun  = b.get('dogum_gun', '')
    ay   = b.get('dogum_ay', '')
    yil  = b.get('dogum_yil', '')
    yil2 = yil[2:] if len(yil) == 4 else ''

    parcalar = [p for p in [gun, ay, yil, yil2] if p]

    # Tekli
    for p in parcalar:
        kombinasyonlar.add(p)

    # İkili
    if gun and ay:
        kombinasyonlar.add(gun + ay)
        kombinasyonlar.add(ay + gun)
    if gun and yil:
        kombinasyonlar.add(gun + yil)
        kombinasyonlar.add(yil + gun)
    if ay and yil:
        kombinasyonlar.add(ay + yil)
        kombinasyonlar.add(yil + ay)

    # Üçlü
    if gun and ay and yil:
        kombinasyonlar.add(gun + ay + yil)
        kombinasyonlar.add(yil + ay + gun)
        kombinasyonlar.add(gun + ay + yil2)

    return kombinasyonlar


def wordlist_uret(b):
    """Ana üretim fonksiyonu"""
    print(f"\n{R.MAVI}[*] Kelimeler analiz ediliyor...{R.SIFIRLA}")

    baz_kelimeler, ham_kelimeler = baz_kelimeleri_uret(b)
    wordlist = set()

    # --- Baz kelimeler ---
    genisletilmis = set()

    for kelime in ham_kelimeler:
        if not kelime:
            continue
        alt_set = {kelime, kelime.lower(), kelime.upper(), kelime.capitalize()}

        if b['buyuk']:
            alt_set |= buyuk_kucuk_varyasyonlari(kelime)
        if b['leet']:
            for v in list(alt_set):
                alt_set |= leet_varyasyonlari(v)

        genisletilmis |= alt_set

    # --- Tarih kombinasyonları ---
    tarihler = set()
    if b['yil_ekle']:
        tarihler = tarih_kombinasyonlari(b)

    # --- Kelime + ekler kombinasyonları ---
    print(f"{R.MAVI}[*] Kombinasyonlar üretiliyor...{R.SIFIRLA}")

    sayi_ekler = SON_EKLER_SAYI if b['sayi_ekleri'] else ['']
    ozel_ekler = SON_EKLER_OZEL if b['ozel_ekler'] else ['']

    for kelime in genisletilmis:
        # Sade
        wordlist.add(kelime)

        # Kelime + sayı
        if b['sayi_ekleri']:
            for s in sayi_ekler:
                wordlist.add(kelime + s)

        # Kelime + özel
        if b['ozel_ekler']:
            for o in ozel_ekler:
                wordlist.add(kelime + o)

        # Kelime + sayı + özel
        if b['sayi_ekleri'] and b['ozel_ekler']:
            for s in sayi_ekler:
                for o in ozel_ekler:
                    wordlist.add(kelime + s + o)

        # Tarih ekleri
        if tarihler:
            for t in tarihler:
                wordlist.add(kelime + t)
                wordlist.add(t + kelime)
                if b['ozel_ekler']:
                    wordlist.add(kelime + t + '!')
                    wordlist.add(kelime + t + '.')

    # --- İkili kombinasyonlar (ad+soyad, ad+takim vs) ---
    print(f"{R.MAVI}[*] İkili kombinasyonlar ekleniyor...{R.SIFIRLA}")
    for k1 in ham_kelimeler:
        for k2 in ham_kelimeler:
            if k1 and k2 and k1 != k2:
                birlesik = k1 + k2
                wordlist.add(birlesik)
                wordlist.add(birlesik.capitalize())
                if b['sayi_ekleri']:
                    for s in ['1', '12', '123', '2024', '2025']:
                        wordlist.add(birlesik + s)
                if b['ozel_ekler']:
                    wordlist.add(birlesik + '!')

    # --- Uzunluk filtresi ---
    min_u = b['min_uzunluk']
    max_u = b['max_uzunluk']
    wordlist = {w for w in wordlist if min_u <= len(w) <= max_u}

    return sorted(wordlist)


def kaydet(wordlist, dosya_adi):
    with open(dosya_adi, 'w', encoding='utf-8') as f:
        for kelime in wordlist:
            f.write(kelime + '\n')
    print(f"\n  {R.YESIL}{R.KALIN}[✓] {len(wordlist)} kelime '{dosya_adi}' dosyasına kaydedildi!{R.SIFIRLA}")


def main():
    print(BANNER)

    print(f"  {R.MAVI}Bu tool, pentest / CTF / kendi hesabını test etme amaçlıdır.{R.SIFIRLA}")
    print(f"  {R.MAVI}Yetkisiz sistemlerde kullanmak yasaldır.{R.SIFIRLA}\n")

    # Bilgi toplama
    bilgi = bilgi_topla()

    # Çıktı dosyası adı
    print(f"\n  {R.KALIN}── Çıktı ──{R.SIFIRLA}")
    dosya = sor("Wordlist dosya adı (varsayılan: wordlist.txt)")
    if not dosya:
        isim = bilgi.get('ad', 'wordlist')
        dosya = f"{isim}_wordlist.txt" if isim else "wordlist.txt"

    # Üretim
    wordlist = wordlist_uret(bilgi)

    # Özet
    print(f"\n{R.KALIN}{R.CYAN}{'='*40}")
    print(f"  ÖZET")
    print(f"{'='*40}{R.SIFIRLA}")
    print(f"  Toplam kelime : {R.YESIL}{R.KALIN}{len(wordlist)}{R.SIFIRLA}")
    print(f"  Min uzunluk   : {bilgi['min_uzunluk']}")
    print(f"  Max uzunluk   : {bilgi['max_uzunluk']}")
    print(f"  Leet speak    : {'✓' if bilgi['leet'] else '✗'}")
    print(f"  Büyük/küçük   : {'✓' if bilgi['buyuk'] else '✗'}")

    # Önizleme
    print(f"\n{R.SARI}  İlk 10 kelime:{R.SIFIRLA}")
    for k in wordlist[:10]:
        print(f"    {k}")
    if len(wordlist) > 10:
        print(f"    ... ve {len(wordlist)-10} kelime daha")

    kaydet(wordlist, dosya)
    print(f"\n  {R.CYAN}Kullanım: hashcat -a 0 hash.txt {dosya}{R.SIFIRLA}")
    print(f"  {R.CYAN}          hydra -L users.txt -P {dosya} ...{R.SIFIRLA}\n")


if __name__ == "__main__":
    main()
