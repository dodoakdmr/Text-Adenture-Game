import os
import sys
import time
import random
import select
import tty
import termios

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


def clear():
    os.system("cls" if os.name == "nt" else "clear")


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
    clear()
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
    clear()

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


def main():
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

            spawn_chance = 0.20  # sabit kalsın, sadece hız değişsin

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
                break

            render(wave_no, score, total_target, player_lane_idx, lasers, jump_flash)

            if score >= total_target:
                clear()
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
                break

            if jump_flash > 0:
                jump_flash -= 1

            time.sleep(tick_speed)

    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        show_cursor()


if __name__ == "__main__":
    main()