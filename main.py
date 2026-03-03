import time
import sys


def sure (toplamSaniye):
    while toplamSaniye > 0 :
        dakika = toplamSaniye //60
        saniye = toplamSaniye % 60


        zaman = f"{dakika :02d} : {saniye :02d}"

        sys.stdout.write(f"\rKalan Süre: {zaman}")
        sys.stdout.flush()

        time.sleep(1)
        toplamSaniye -=1

sys.stdout.write("\rGeri Sayım Tamamlandı!      \n")
sys.stdout.flush()


if __name__ == "__main__":
    print("Python Konsol Geri Sayım Zamanlayıcısına Hoş Geldiniz!")

    while True :
        try:
            Sure = int(input("lütfen süreyi giriniz"))
            if Sure < 0 :
                print("lütfen pozitif bir değer giriniz")
                continue
            break
        except ValueError :
            print("geçersiz değer girdiniz lütfen sayı giriniz")

    toplamSaniye = Sure * 60
    sure(toplamSaniye)