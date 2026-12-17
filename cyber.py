import os, random, string, datetime, time

# ========== COLOURS ==========
R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[94m"
P = "\033[95m"
C = "\033[96m"
W = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

# ========== BANNER ==========
def banner():
    os.system("clear")
    print(f"{P}╔══════════════════════════════════════════╗{RESET}")
    print(f"{C}║                                          ║{RESET}")
    print(f"{G}║   ██████╗██╗   ██╗██████╗ ███████╗██████╗  ║{RESET}")
    print(f"{G}║  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗ ║{RESET}")
    print(f"{Y}║  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝ ║{RESET}")
    print(f"{Y}║  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗ ║{RESET}")
    print(f"{B}║  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║ ║{RESET}")
    print(f"{B}║   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝ ║{RESET}")
    print(f"{C}║                                          ║{RESET}")
    print(f"{P}║      W A R R I O R  T O O L K I T          ║{RESET}")
    print(f"{P}╚══════════════════════════════════════════╝{RESET}")
    print(f"{Y}  Author : Cyber Warrior | Karachi{RESET}")
    print(f"{G}  GitHub : github.com/cyberwarrior{RESET}")
    print(f"{C}  Version: v2.0 - PRO{RESET}")
    print("")

# ========== STYLES ==========
def style_text(text, style):
    if style == "1":
        return text.upper()
    elif style == "2":
        return text.lower()
    elif style == "3":
        return "★ " + text + " ★"
    elif style == "4":
        return "« " + text + " »"
    elif style == "5":
        return " ".join(list(text))
    else:
        return text

while True:
    banner()
    print(f"{G}[01]{RESET} {W}System Info")
    print(f"{G}[02]{RESET} {W}Password Generator")
    print(f"{G}[03]{RESET} {W}My IP")
    print(f"{G}[04]{RESET} {W}Date & Time")
    print(f"{G}[05]{RESET} {W}Storage Check")
    print(f"{G}[06]{RESET} {W}Battery Info")
    print(f"{G}[07]{RESET} {W}Stylish Name Maker")
    print(f"{G}[08]{RESET} {W}Text Colour Changer")
    print(f"{G}[09]{RESET} {W}Banner Maker")
    print(f"{G}[10]{RESET} {W}Font Styler")
    print(f"{G}[11]{RESET} {W}Bio Generator")
    print(f"{G}[12]{RESET} {W}Hashtag Generator")
    print(f"{G}[13]{RESET} {W}Joke")
    print(f"{G}[14]{RESET} {W}Calculator")
    print(f"{G}[15]{RESET} {W}Dice / Coin")
    print(f"{R}[00]{RESET} {W}Exit")
    print("")

    c = input(f"{Y}╚═➤ Choose : {RESET}")

    if c == "1":
        os.system("uname -a")
    elif c == "2":
        print(f"{G}" + ''.join(random.choice(string.ascii_letters+"1234567890!@#") for i in range(16)) + f"{RESET}")
    elif c == "3":
        os.system("curl ifconfig.me"); print("")
    elif c == "4":
        print(datetime.datetime.now())
    elif c == "5":
        os.system("df -h")
    elif c == "6":
        os.system("dumpsys battery | head -12")
    elif c == "7":
        n = input("Naam likho: ")
        print(f"{C}1. UPPER 2. lower 3. ★ Star ★ 4. « Style » 5. S P A C E{RESET}")
        s = input("Style choose 1-5: ")
        print(f"{P}{style_text(n, s)}{RESET}")
    elif c == "8":
        t = input("Text likho: ")
        print(f"{R}1.Red {G}2.Green {Y}3.Yellow {B}4.Blue {P}5.Pink {C}6.Cyan{RESET}")
        col = input("Colour 1-6: ")
        colors = {"1":R,"2":G,"3":Y,"4":B,"5":P,"6":C}
        print(colors.get(col, W) + t + RESET)
    elif c == "9":
        n = input("Banner ke liye naam: ")
        os.system(f"figlet '{n}'")
    elif c == "10":
        t = input("Text likho: ")
        print(f"{BOLD}{t}{RESET}")
        print(f"*** {t} ***")
        print(f"### {t.upper()} ###")
        print(f"~~~ {t} ~~~")
    elif c == "11":
        print(random.choice([f"{G}Cyber Warrior | Karachi | Code. Learn. Repeat.{RESET}", f"{C}Future Hacker | Python Lover{RESET}", f"{Y}Termux King | 100+ Tools{RESET}"]))
    elif c == "12":
        print(f"{C}#cyber #hacking #termux #python #karachi #viral{RESET}")
    elif c == "13":
        print(random.choice(["Termux is life!", "Hacker never sleeps!", "Python is best!"]))
    elif c == "14":
        print(eval(input("Jaise 2+2: ")))
    elif c == "15":
        print("Dice:", random.randint(1,6), "| Coin:", random.choice(["Head","Tail"]))
    elif c == "00":
        print(f"{G}Thanks for using Cyber Warrior!{RESET}")
        break
    else:
        print(f"{R}Ghalat number!{RESET}")

    input(f"\n{Y}Enter dabao wapis jane ke liye...{RESET}")
