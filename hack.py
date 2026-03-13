import os
import random

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def render_hack_device(grid):
    RESET = "\033[0m"
    CYAN = "\033[38;2;120;220;255m"
    GREEN = "\033[38;2;120;255;160m"
    YELLOW = "\033[38;2;255;220;120m"
    RED = "\033[38;2;255;100;100m"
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

    clear()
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


if __name__ == "__main__":
    hack_sudoku_game()