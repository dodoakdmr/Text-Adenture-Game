import random
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")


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

    # Üst gövde
    print(f"{BLUE}          ╭──────────────────────╮{RESET}")
    print(f"{BLUE}          │{RESET} {YELLOW}   KİLİT GÖVDESİ{RESET}     {BLUE}│{RESET}")

    # Seçim oku
    print("           ", end="")
    for i in range(5):
        if i == selected:
            print(f"  {YELLOW}▲{RESET}  ", end="")
        else:
            print("     ", end="")
    print()

    # Pin numaraları
    print("            ", end="")
    for i in range(5):
        if i == selected:
            print(f"{YELLOW}[{i+1}]{RESET} ", end="")
        else:
            print(f"{GRAY} {i+1}  {RESET}", end="")
    print()

    # Pin alanı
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

    # Alt gövde / anahtar yuvası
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
    max_attempts = 2

    while True:
        clear()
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

            clear()
            render_lock(pins, selected, failed_attempts, max_attempts)

            if success:
                print("🔓 Kilit açıldı! Tebrikler patron.")
                break
            else:
                failed_attempts += 1

                if failed_attempts >= max_attempts:
                    clear()
                    render_lock(pins, selected, failed_attempts, max_attempts)
                    print("💥 İki kez yanlış denedin. Maymuncuk kırıldı, kilit açılamadı.")
                    break
                else:
                    print("⚠️ Kilit açılmadı. Maymuncuk zorlandı.")
                    input("Devam etmek için Enter...")

        else:
            print("Yanlış hareket ettin maymuncuk kırıldı.")
            input("Devam etmek için Enter...")


if __name__ == "__main__":
    lockpick_game()
