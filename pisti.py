import pygame
import random
import sys

pygame.init()

GENISLIK, YUKSEKLIK = 900, 650
EKRAN = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("Pişti - AI vs Oyuncu")

SAAT = pygame.time.Clock()
FONT = pygame.font.SysFont("segoe ui symbol", 24)
BUYUK_FONT = pygame.font.SysFont("segoe ui symbol", 32)

KART_GEN, KART_YUK = 80, 110

sayı = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
kart_tipleri = ['♠', '♥', '♦', '♣']
deste = [(s, k) for s in sayı for k in kart_tipleri]
random.shuffle(deste)

oyuncu_toplanan = []
ai_toplanan = []
oyuncu_pişti = 0
ai_pişti = 0
son_kazanan = None
görülen_sayilar = {s: 0 for s in sayı}

yer = deste[:4]
oyuncu_eli = deste[4:8]
ai_eli = deste[8:12]
deste = deste[12:]

for s, k in yer:
    görülen_sayilar[s] += 1

oyun_bitti = False
oyuncu_puan = 0
ai_puan = 0

son_mesajlar = ["Oyun basladı."]

def yaz(metin):
    global son_mesajlar
    print(metin)
    son_mesajlar.append(metin)
    if len(son_mesajlar) > 3:
        son_mesajlar.pop(0)


def kart_yazisi(k):
    s, t = k
    return f"{s}{t}"

def kart_ciz(kart, x, y):
    s, t = kart
    pygame.draw.rect(EKRAN, (245, 245, 245), (x, y, KART_GEN, KART_YUK))
    pygame.draw.rect(EKRAN, (0, 0, 0), (x, y, KART_GEN, KART_YUK), 2)
    renk = (200, 0, 0) if t in ['♥', '♦'] else (0, 0, 0)
    yazi = FONT.render(kart_yazisi(kart), True, renk)
    rect = yazi.get_rect(center=(x + KART_GEN//2, y + KART_YUK//2))
    EKRAN.blit(yazi, rect)

def ekran_ciz():
    EKRAN.fill((0, 100, 0))
    if yer:
        kart_ciz(yer[-1], GENISLIK//2 - KART_GEN//2, YUKSEKLIK//2 - KART_YUK//2)

    oyuncu_rectler = []
    x_bas = 80
    y_bas = YUKSEKLIK - KART_YUK - 40
    for i, k in enumerate(oyuncu_eli):
        x = x_bas + i * (KART_GEN + 15)
        kart_ciz(k, x, y_bas)
        oyuncu_rectler.append(pygame.Rect(x, y_bas, KART_GEN, KART_YUK))

    bilgi1 = FONT.render(f"Destede: {len(deste)}  Yerde: {len(yer)}", True, (255, 255, 255))
    bilgi2 = FONT.render(f"Pisti (Oyuncu: {oyuncu_pişti} | AI: {ai_pişti})", True, (255, 255, 255))
    EKRAN.blit(bilgi1, (20, 20))
    EKRAN.blit(bilgi2, (20, 45))

    y_pos = 100
    for mesaj in son_mesajlar:
        satir = FONT.render(mesaj, True, (255, 255, 0))
        EKRAN.blit(satir, (20, y_pos))
        y_pos += 25

    return oyuncu_rectler

def oyuncu_hamlesi(secim_index):
    global yer, oyuncu_eli, oyuncu_toplanan, oyuncu_pişti, son_kazanan
    oynanan = oyuncu_eli.pop(secim_index)
    yaz(f"Oyuncu {oynanan} oynadı.")
    görülen_sayilar[oynanan[0]] += 1

    if yer:
        üst = yer[-1]
        if oynanan[0] == üst[0]:
            oyuncu_toplanan += yer + [oynanan]
            son_kazanan = "oyuncu"
            if len(yer) == 1:
                yaz("Pişti! Oyuncu masayı aldı.")
                oyuncu_pişti += 1
            else:
                yaz("Oyuncu masadaki kartları aldı.")
            yer.clear()
        elif oynanan[0] == 'J':
            oyuncu_toplanan += yer + [oynanan]
            son_kazanan = "oyuncu"
            yaz("Oyuncu vale ile masadaki kartları aldı.")
            yer.clear()
        else:
            yer.append(oynanan)
    else:
        if oynanan[0] == 'J':
            yaz("Oyuncu vale oynadı ama yer boştu.")
        yer.append(oynanan)

def ai_hamlesi():
    global yer, ai_eli, ai_toplanan, ai_pişti, son_kazanan
    if not ai_eli:
        return
    ai_kart = None

    if yer:
        üst = yer[-1]
        for k in ai_eli:
            if k[0] == üst[0]:
                ai_kart = k
                break
    if ai_kart is None and yer:
        for k in ai_eli:
            if k[0] == 'J':
                ai_kart = k
                break
    if ai_kart is None:
        önemsiz = []
        değerli = []
        for k in ai_eli:
            s, t = k
            if s in ['A', 'J'] or (s == '10' and t == '♦') or (s == '2' and t == '♣'):
                değerli.append(k)
            else:
                önemsiz.append(k)
        aday = önemsiz if önemsiz else ai_eli
        ai_kart = max(aday, key=lambda x: görülen_sayilar[x[0]])

    ai_eli.remove(ai_kart)
    yaz(f"AI {ai_kart} oynadı.")
    görülen_sayilar[ai_kart[0]] += 1

    if yer:
        üst = yer[-1]
        if ai_kart[0] == üst[0]:
            ai_toplanan += yer + [ai_kart]
            son_kazanan = "ai"
            if len(yer) == 1:
                yaz("Pişti! AI masayı aldı.")
                ai_pişti += 1
            else:
                yaz("AI masadaki kartları aldı.")
            yer.clear()
        elif ai_kart[0] == 'J':
            ai_toplanan += yer + [ai_kart]
            son_kazanan = "ai"
            yaz("AI vale ile masadaki kartları aldı.")
            yer.clear()
        else:
            yer.append(ai_kart)
    else:
        yer.append(ai_kart)

def puan_hesapla():
    global oyuncu_puan, ai_puan
    oyuncu_puan = 0
    ai_puan = 0

    if len(oyuncu_toplanan) > len(ai_toplanan):
        oyuncu_puan += 3
    elif len(ai_toplanan) > len(oyuncu_toplanan):
        ai_puan += 3

    for s, k in oyuncu_toplanan:
        if s in ['A', 'J']:
            oyuncu_puan += 1
        if s == '10' and k == '♦':
            oyuncu_puan += 3
        if s == '2' and k == '♣':
            oyuncu_puan += 2
    oyuncu_puan += oyuncu_pişti * 10

    for s, k in ai_toplanan:
        if s in ['A', 'J']:
            ai_puan += 1
        if s == '10' and k == '♦':
            ai_puan += 3
        if s == '2' and k == '♣':
            ai_puan += 2
    ai_puan += ai_pişti * 10

    print("--- SONUÇLAR ---")
    print("Oyuncu puanı:", oyuncu_puan)
    print("AI puanı:", ai_puan)
    if oyuncu_puan > ai_puan:
        print("Oyuncu kazandı!")
    elif ai_puan > oyuncu_puan:
        print("AI kazandı!")
    else:
        print("Berabere.")

running = True
while running:
    SAAT.tick(30)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if not oyun_bitti and e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            mouse_x, mouse_y = e.pos
            if not oyuncu_eli and not ai_eli and len(deste) >= 8:
                oyuncu_eli = deste[:4]
                ai_eli = deste[4:8]
                deste = deste[8:]
                yaz("Yeni kartlar dağıtıldı.")
            oyuncu_rectler = ekran_ciz()
            for i, r in enumerate(oyuncu_rectler):
                if r.collidepoint(mouse_x, mouse_y):
                    oyuncu_hamlesi(i)
                    ai_hamlesi()
                    break

    if not oyun_bitti and len(deste) == 0 and not oyuncu_eli and not ai_eli:
        if yer:
            if son_kazanan == "oyuncu":
                oyuncu_toplanan += yer
                yaz("Son kalan kartlar oyuncuya gitti.")
            elif son_kazanan == "ai":
                ai_toplanan += yer
                yaz("Son kalan kartlar AI'e gitti.")
        puan_hesapla()
        oyun_bitti = True

    ekran_ciz()
    if oyun_bitti:
        sonuc = BUYUK_FONT.render(
            f"Skor -> Oyuncu: {oyuncu_puan} | AI: {ai_puan}",
            True,
            (255, 255, 255)
        )
        
        sonuc_rect = sonuc.get_rect(topright=(GENISLIK - 20, 20))
        EKRAN.blit(sonuc, sonuc_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()



