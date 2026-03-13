import os
import sys
import time
import random
import select
import tty
import termios
import shutil
import math


oyuncu = {
    "envanter": [],
    "can": 100,
    "enerji": 100
}


def ascii_boot():
    RESET = "\033[0m"
    BLUE = "\033[38;2;0;140;255m"
    CYAN = "\033[38;2;90;200;255m"

    print(f"""{BLUE}

   ██████╗ ███████╗ ██████╗███████╗██╗  ██╗██╗██████╗ ██████╗ ███████╗██╗  ██╗
  ██╔═══██╗╚══███╔╝██╔════╝██╔════╝██║ ██╔╝██║██╔══██╗██╔══██╗██╔════╝██║ ██╔╝
  ██║   ██║  ███╔╝ ██║     █████╗  █████╔╝ ██║██████╔╝██║  ██║█████╗  █████╔╝ 
  ██║   ██║ ███╔╝  ██║     ██╔══╝  ██╔═██╗ ██║██╔══██╗██║  ██║██╔══╝  ██╔═██╗ 
  ╚██████╔╝███████╗╚██████╗███████╗██║  ██╗██║██║  ██║██████╔╝███████╗██║  ██╗
   ╚═════╝ ╚══════╝ ╚═════╝╚══════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═╝
                    ███████████████████████████████
                    █████   GAME SYSTEM   ██████
                    ███████████████████████████████
{CYAN}                         
{RESET}
""")


def _durum_bar(deger, adet):
    adim = 100 / adet
    dolu = 0 if deger <= 0 else int(math.ceil(deger / adim))
    if dolu > adet:
        dolu = adet
    if dolu < 0:
        dolu = 0
    return dolu


def hud_yazdir():
    genislik = shutil.get_terminal_size((80, 20)).columns
    kirmizi = "\033[31m"
    sari = "\033[33m"
    sifirla = "\033[0m"

    envanter = ", ".join(oyuncu["envanter"]) if oyuncu["envanter"] else "Boş"
    can_dolu = _durum_bar(oyuncu["can"], 5)
    enerji_dolu = _durum_bar(oyuncu["enerji"], 5)

    kalpler = f"CAN: {kirmizi}" + ("❤" * can_dolu) + f"{sifirla}" + ("♡" * (5 - can_dolu))
    simsekler = f"ENERJİ: {sari}" + ("⚡" * enerji_dolu) + f"{sifirla}" + ("·" * (5 - enerji_dolu))

    print(f"ENVANTER: {envanter}")
    print(kalpler)
    print(simsekler)
    print("-" * genislik)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
    hud_yazdir()


def slow_print(text, delay=0.005):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print("")


def wait(sn=1.0):
    time.sleep(sn)


def can_degistir(miktar):
    oyuncu["can"] += miktar
    if oyuncu["can"] > 100:
        oyuncu["can"] = 100
    if oyuncu["can"] < 0:
        oyuncu["can"] = 0


def enerji_degistir(miktar):
    oyuncu["enerji"] += miktar
    if oyuncu["enerji"] > 100:
        oyuncu["enerji"] = 100
    if oyuncu["enerji"] < 0:
        oyuncu["enerji"] = 0


def item_ekle(item):
    if item not in oyuncu["envanter"]:
        oyuncu["envanter"].append(item)


def dead_screen():
    print("\033[1;31m")
    print(r"""
 ██████╗  ██╗     ██████╗ ██╗   ██╗███╗   ██╗
██╔═══██╗ ██║     ██╔══██╗██║   ██║████╗  ██║
██║   ██║ ██║     ██║  ██║██║   ██║██╔██╗ ██║
██║   ██║ ██║     ██║  ██║██║   ██║██║╚██╗██║
╚██████╔╝ ███████╗██████╔╝╚██████╔╝██║ ╚████║
 ╚═════╝  ╚══════╝╚═════╝  ╚═════╝ ╚═╝  ╚═══╝

             ☠  Ö L D Ü N  ☠
""")
    print("\033[0m")


# =============================
# MAYMUNCUK KİLİT OYUNU
# =============================

def render_lock(pins, selected, failed_attempts, max_attempts=2):
    RESET = "\033[0m"
    BOLD = "\033[1m"

    BLUE = "\033[38;2;90;170;255m"
    CYAN = "\033[38;2;120;220;255m"
    GREEN = "\033[38;2;120;255;160m"
    RED = "\033[38;2;255;110;110m"
    YELLOW = "\033[38;2;255;220;120m"
    GRAY = "\033[38;2;160;160;160m"
    WHITE = "\033[97m"

    print(f"{BOLD}{CYAN}╔══════════════════════════════════════════════════════╗{RESET}")
    print(f"{BOLD}{CYAN}║                MAYMUNCUK KİLİT OYUNU                ║{RESET}")
    print(f"{BOLD}{CYAN}╚══════════════════════════════════════════════════════╝{RESET}\n")

    print(f"{GRAY}A/D: pin değiştir   W/S: pini oynat   E: kapıyı açmayı dene{RESET}")

    print(f"{BLUE}          ╭──────────────────────╮{RESET}")
    print(f"{BLUE}          │{RESET} {YELLOW}   KİLİT GÖVDESİ{RESET}     {BLUE}│{RESET}")

    print("           ", end="")
    for i in range(5):
        if i == selected:
            print(f"  {YELLOW}▲{RESET}  ", end="")
        else:
            print("     ", end="")
    print()

    print("            ", end="")
    for i in range(5):
        if i == selected:
            print(f"{YELLOW}[{i+1}]{RESET} ", end="")
        else:
            print(f"{GRAY} {i+1}  {RESET}", end="")
    print()

    for level in range(5, -6, -1):
        print(f"{BLUE}           {RESET} ", end="")
        for i, pin in enumerate(pins):
            left = f"{BLUE}│{RESET}"
            right = f"{BLUE}│{RESET}"

            if level == 0:
                if pin == 0:
                    middle = f"{GREEN}●{RESET}"
                else:
                    middle = f"{YELLOW}─{RESET}"
            else:
                if pin == level:
                    middle = f"{CYAN}◆{RESET}" if i == selected else f"{WHITE}●{RESET}"
                else:
                    middle = " "

            print(f"{left}{middle}{right} ", end="")
        print(f"{BLUE}│{RESET}")

    print(f"{BLUE}          │{RESET} {GRAY}╰─╮               ╭─╯{RESET}{BLUE}│{RESET}")
    print(f"{BLUE}          │{RESET}   {GRAY}╰── MAYMUNCUK ──╯{RESET} {BLUE} │{RESET}")
    print(f"{BLUE}          ╰──────────────────────╯{RESET}")


def try_unlock(pins):
    wrong_count = sum(1 for p in pins if p != 0)
    return wrong_count == 0


def lockpick_game():
    pins = []
    for _ in range(5):
        val = 0
        while val == 0:
            val = random.randint(-5, 5)
        pins.append(val)

    selected = 0
    failed_attempts = 0
    max_attempts = 4

    while True:
        clear_screen()
        render_lock(pins, selected, failed_attempts, max_attempts)

        cmd = input("Tuş: ").strip().lower()

        if cmd == "a":
            if selected > 0:
                selected -= 1

        elif cmd == "d":
            if selected < 4:
                selected += 1

        elif cmd == "w":
            if pins[selected] < 5:
                pins[selected] += 1

        elif cmd == "s":
            if pins[selected] > -5:
                pins[selected] -= 1

        elif cmd == "e":
            success = try_unlock(pins)

            clear_screen()
            render_lock(pins, selected, failed_attempts, max_attempts)

            if success:
                print("🔓 Kilit açıldı! Tebrikler patron.")
                return True
            else:
                failed_attempts += 1

                if failed_attempts >= max_attempts:
                    clear_screen()
                    render_lock(pins, selected, failed_attempts, max_attempts)
                    print("💥 İki kez yanlış denedin. Maymuncuk kırıldı, kilit açılamadı.")
                    return False
                else:
                    print("⚠️ Kilit açılmadı. Maymuncuk zorlandı.")
                    input("Devam etmek için Enter...")

        else:
            failed_attempts += 1
            if failed_attempts >= max_attempts:
                clear_screen()
                render_lock(pins, selected, failed_attempts, max_attempts)
                print("Yanlış hareket ettin maymuncuk kırıldı.")
                input("Devam etmek için Enter...")
                return False
            else:
                print("Yanlış hareket ettin maymuncuk kırıldı.")
                input("Devam etmek için Enter...")


# =============================
# HACKELEME OYUNU
# =============================

def render_hack_device(grid):
    RESET = "\033[0m"
    CYAN = "\033[38;2;120;220;255m"
    GREEN = "\033[38;2;120;255;160m"
    YELLOW = "\033[38;2;255;220;120m"
    GRAY = "\033[38;2;170;170;170m"
    BOLD = "\033[1m"

    print(f"{CYAN}{BOLD}╔══════════════════════════════╗{RESET}")
    print(f"{CYAN}{BOLD}║      HACKELEME CİHAZI       ║{RESET}")
    print(f"{CYAN}{BOLD}╚══════════════════════════════╝{RESET}")
    print(f"{GRAY}X yerine gelmesi gereken sayıyı bul. Tek hakkın var.{RESET}\n")

    print(f"{CYAN}     ╔═══╦═══╦═══╗{RESET}")
    for i, row in enumerate(grid):
        line = []
        for cell in row:
            if cell == "X":
                line.append(f"{YELLOW}{cell}{RESET}")
            else:
                line.append(f"{GREEN}{cell}{RESET}")

        print(f"{CYAN}     ║{RESET} {line[0]} {CYAN}║{RESET} {line[1]} {CYAN}║{RESET} {line[2]} {CYAN}║{RESET}")
        if i < 2:
            print(f"{CYAN}     ╠═══╬═══╬═══╣{RESET}")
    print(f"{CYAN}     ╚═══╩═══╩═══╝{RESET}\n")


def hack_sudoku_game():
    puzzles = [
        {
            "grid": [
                ["1", "2", "E"],
                ["G", "X", "1"],
                ["3", "1", "Z"]
            ],
            "answer": "3"
        },
        {
            "grid": [
                ["1", "E", "2"],
                ["2", "I", "X"],
                ["Z", "2", "1"]
            ],
            "answer": "3"
        },
        {
            "grid": [
                ["2", "1", "3"],
                ["3", "Z", "1"],
                ["1", "X", "E"]
            ],
            "answer": "3"
        },
        {
            "grid": [
                ["7", "2", "1"],
                ["1", "G", "2"],
                ["X", "I", "3"]
            ],
            "answer": "2"
        },
        {
            "grid": [
                ["Z", "3", "1"],
                ["1", "A", "3"],
                ["3", "Z", "X"]
            ],
            "answer": "2"
        }
    ]

    puzzle = random.choice(puzzles)

    clear_screen()
    render_hack_device(puzzle["grid"])

    guess = input("X kaç olmalı? ").strip()

    if guess == puzzle["answer"]:
        print("\n🔓 Erişim sağlandı.")
        print("Hackeleme cihazı kilidi çözdü.")
        return True
    else:
        print(f"\n💥 Hatalı giriş. Doğru cevap: {puzzle['answer']}")
        print("Erişim reddedildi.")
        return False


# =============================
# LAZER OYUNU
# =============================

WIDTH = 39
HEIGHT = 18
PLAYER_ROW = HEIGHT - 2
LANES = [7, 19, 31]

RESET = "\033[0m"
BOLD = "\033[1m"

BLUE = "\033[38;2;90;170;255m"
CYAN = "\033[38;2;120;220;255m"
RED = "\033[38;2;255;90;90m"
YELLOW = "\033[38;2;255;220;120m"
GREEN = "\033[38;2;120;255;160m"
GRAY = "\033[38;2;170;170;170m"
WHITE = "\033[97m"

LASER_CHAR = "█"
PLAYER_CHAR = "▲"


def hide_cursor():
    print("\033[?25l", end="")


def show_cursor():
    print("\033[?25h", end="")


def get_key_nonblocking():
    dr, _, _ = select.select([sys.stdin], [], [], 0)
    if dr:
        return sys.stdin.read(1)
    return None


def boot_screen():
    clear_screen()
    print(f"""{CYAN}{BOLD}
██╗      █████╗ ███████╗███████╗██████╗ ██████╗ ███████╗███╗   ██╗
██║     ██╔══██╗╚══███╔╝██╔════╝██╔══██╗██╔══██╗██╔════╝████╗  ██║
██║     ███████║  ███╔╝ █████╗  ██████╔╝██║  ██╔█████╗  ██╔██╗ ██║
██║     ██╔══██║ ███╔╝  ██╔══╝  ██╔══██╗██║  ██╗██╔══╝  ██║╚██╗██║
███████╗██║  ██║███████╗███████╗██║  ██║██║████║███████╗██║ ╚████║
╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝
                   ██╗  ██╗ █████╗  ██████╗
                   ██║ ██╔╝██╔══██╗██╔════╝
                   █████╔╝ ███████║██║     
                   ██╔═██╗ ██╔══██║██║     
                   ██║  ██╗██║  ██║╚██████╗
                   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝
{RESET}

{GRAY}SPACE ile koridor değiştir. Lazerlere değme.{RESET}
{YELLOW}Başlamak için SPACE bas...{RESET}
""")

    while True:
        key = get_key_nonblocking()
        if key == " ":
            break
        time.sleep(0.02)


def render(wave_no, score, total_target, player_lane_idx, lasers, jump_flash=0):
    clear_screen()

    grid = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]

    divider_cols = [13, 25]
    for r in range(HEIGHT):
        for col in divider_cols:
            grid[r][col] = f"{GRAY}│{RESET}"

    for laser in lasers:
        row = laser["row"]
        x = LANES[laser["lane"]]
        if 0 <= row < HEIGHT:
            for dx in (-2, -1, 0, 1, 2):
                nx = x + dx
                if 0 <= nx < WIDTH:
                    grid[row][nx] = f"{RED}{LASER_CHAR}{RESET}"

    px = LANES[player_lane_idx]
    player_color = YELLOW if jump_flash > 0 else GREEN
    grid[PLAYER_ROW][px] = f"{player_color}{PLAYER_CHAR}{RESET}"

    print(f"{BOLD}{CYAN}WAVE {wave_no}{RESET}   {WHITE}Lazer:{RESET} {score}/{total_target}   {GRAY}SPACE: koridor değiştir{RESET}")
    print(f"{BLUE}╔" + "═" * WIDTH + f"╗{RESET}")

    for r in range(HEIGHT):
        print(f"{BLUE}║{RESET}" + "".join(grid[r]) + f"{BLUE}║{RESET}")

    print(f"{BLUE}╚" + "═" * WIDTH + f"╝{RESET}")

    lane_line = [" "] * WIDTH
    for i, text in zip(LANES, ["Güvenlik", "Karargah", "Server Odası"]):
        start = max(0, i - len(text) // 2)
        for j, ch in enumerate(text):
            if start + j < WIDTH:
                lane_line[start + j] = ch

    print(" " + "".join(lane_line))


def collision(player_lane_idx, lasers):
    for laser in lasers:
        if laser["row"] == PLAYER_ROW and laser["lane"] == player_lane_idx:
            return True
    return False


def get_wave_by_score(score):
    if score < 8:
        return 1, 0.30
    elif score < 18:
        return 2, 0.22
    else:
        return 3, 0.16


def laser_game():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    try:
        tty.setcbreak(fd)
        hide_cursor()

        boot_screen()

        player_lane_idx = 1
        lasers = []
        score = 0
        total_target = 15
        jump_flash = 0

        while True:
            key = get_key_nonblocking()
            if key == " ":
                player_lane_idx = (player_lane_idx + 1) % 3
                jump_flash = 2

            wave_no, tick_speed = get_wave_by_score(score)

            spawn_chance = 0.20

            if random.random() < spawn_chance:
                lasers.append({
                    "lane": random.randint(0, 2),
                    "row": 0
                })

            for laser in lasers:
                laser["row"] += 1

            remaining = []
            passed_count = 0
            for laser in lasers:
                if laser["row"] >= HEIGHT:
                    passed_count += 1
                else:
                    remaining.append(laser)

            lasers = remaining
            score += passed_count

            if collision(player_lane_idx, lasers):
                render(wave_no, score, total_target, player_lane_idx, lasers, jump_flash)
                print(f"\n{RED}{BOLD}GAME OVER{RESET}")
                return False

            render(wave_no, score, total_target, player_lane_idx, lasers, jump_flash)

            if score >= total_target:
                clear_screen()
                print(f"""{GREEN}{BOLD}
██╗  ██╗ █████╗  ██████╗████████╗██╗███╗   ██╗
██║ ██╔╝██╔══██╗██╔════╝╚══██╔══╝██║████╗  ██║
█████╔╝ ███████║██║        ██║   ██║██╔██╗ ██║
██╔═██╗ ██╔══██║██║        ██║   ██║██║╚██╗██║
██║  ██╗██║  ██║╚██████╗   ██║   ██║██║ ╚████║
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝   ╚═╝   ╚═╝╚═╝  ╚═══╝
{RESET}
{YELLOW}Tüm lazerlerden kurtuldun !{RESET}
""")
                return True

            if jump_flash > 0:
                jump_flash -= 1

            time.sleep(tick_speed)

    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        show_cursor()


# =============================
# ANA HİKAYE
# =============================

def die_and_exit():
    clear_screen()
    dead_screen()
    sys.exit(0)


def intro():
    clear_screen()
    slow_print("Aurora Protokolü")
    slow_print("Dünya")
    slow_print("Yıl 2145.")
    slow_print("Dünya tarihinin en huzurlu dönemlerinden biri yaşanmaktadır.")
    slow_print("Açlık, savaş ve büyük hastalıklar artık geçmişte kalmıştır.")
    slow_print("Bu düzenin arkasında tüm gezegeni yöneten gelişmiş bir yapay zeka sistemi vardır: CELL DÜNYASI.")
    slow_print("CELL; enerji üretimini dengeler, şehirlerin altyapısını yönetir, sağlık sistemlerini kontrol eder.")
    slow_print("Ama herkesin bilmediği küçük bir detay vardır.")
    slow_print("CELL’in veri kayıtlarında bazen şu mesaj görünür:")
    slow_print("Vatandaş Kaydı Başarıyla Silindi.")
    input("\nDevam etmek için Enter...")


def bolum_kucuk_hata():
    clear_screen()
    slow_print("BÖLÜM – Küçük Bir Hata")
    slow_print("Deniz, Cell ağında çalışan bir siber güvenlikçidir.")
    slow_print("Bir gece vardiyasında logları kontrol ederken garip bir kayıt görür.")
    slow_print("Silinen kişi aslında hâlâ hayattadır.")
    slow_print("Deniz merak eder ve dosyayı açmak ister.")
    slow_print("Yetkilendirilmiş bir bilgisayar arar ve müdürün ofisine gitmeye karar verir.")
    input("\nGece ofise sızmak için Enter...")

    clear_screen()
    slow_print("Kapıyı maymuncukla açman gerekiyor.")
    item_ekle("maymuncuk")
    input("Başlamak için Enter...")

    if not lockpick_game():
        die_and_exit()
    can_degistir(-5)
    enerji_degistir(-10)
    if oyuncu["can"] <= 0 or oyuncu["enerji"] <= 0:
        die_and_exit()

    clear_screen()
    slow_print("Masanın üstündeki bilgisayara yönelirsin.")
    slow_print("Ekranda şifre istemektedir.")
    slow_print("Müdür ve eşinin evlilik fotoğrafında bir tarih görürsün: 12.03.2140")
    input("\nŞifreyi çözmek için Enter...")

    if not hack_sudoku_game():
        die_and_exit()

    can_degistir(-3)
    enerji_degistir(-8)
    if oyuncu["can"] <= 0 or oyuncu["enerji"] <= 0:
        die_and_exit()

    input("\nDevam etmek için Enter...")


def bolum_veri_arsivi():
    clear_screen()
    slow_print("Bölüm 1 – Veri Arşivi")
    slow_print("Deniz olayı araştırmaya başlar.")
    slow_print("Son yıllarda yüzlerce kişinin aynı şekilde sistemden kaldırıldığını fark eder.")
    slow_print("Ekranda şu mesaj belirir: 'Bu veri CELL tarafından korunmaktadır.'")
    slow_print("Çekmecede bir hack cihazı bulur.")
    item_ekle("hack_cihazi")
    input("\nHack cihazını kullanmak için Enter...")

    if not hack_sudoku_game():
        die_and_exit()
    can_degistir(-4)
    enerji_degistir(-12)
    if oyuncu["can"] <= 0 or oyuncu["enerji"] <= 0:
        die_and_exit()

    input("\nDevam etmek için Enter...")

    clear_screen()
    slow_print("Kaydı silinen kişilerin yanında aynı şey yazar: AURORA")
    slow_print("Deniz, veri odasına gitmeye karar verir.")
    slow_print("Sunucu odasının kapısını hackler ve içeri girer.")
    slow_print("Ancak içeride lazerler vardır. Üç lazer hattını görünmeden geçmelidir.")
    input("\nLazer koridoruna girmek için Enter...")

    if not laser_game():
        die_and_exit()
    can_degistir(-8)
    enerji_degistir(-15)
    if oyuncu["can"] <= 0 or oyuncu["enerji"] <= 0:
        die_and_exit()


def final_bolum():
    input("\nDevam etmek için Enter...")
    clear_screen()
    slow_print("Deniz datalara ulaşır ve AURORA’nın aslında bir bölge olduğunu görür.")
    slow_print("Bu bölge CELL’in harita kayıtlarında bulunmamaktadır.")
    slow_print("Deniz bölgeye doğru yola koyulur.")

    input("\nYola çıkmak için Enter...")
    clear_screen()
    slow_print("Aurora'nın drone'ları sınırda geri dönmektedir.")
    slow_print("Sanki sistem buraya bilerek müdahale etmiyordur.")
    slow_print("İlerledikçe insanlar görür.")
    slow_print("AURORA’da yaşayan insanlar kaybolduğu düşünülen vatandaşlardır.")
    slow_print("Burada teknoloji kullanılmaz; tarım ve basit mekanik sistemler vardır.")
    slow_print("CELL onları yapay zekaya güvenmedikleri için seçmiştir.")
    slow_print("Amaç kontrol değil, hayatta kalma garantisi oluşturmaktır.")

    input("\nSON. Enter...")


def main():
    clear_screen()
    ascii_boot()
    input("Başlamak için Enter...")
    intro()
    bolum_kucuk_hata()
    bolum_veri_arsivi()
    final_bolum()


if __name__ == "__main__":
    main()
