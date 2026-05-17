import os, time, shutil, ctypes
from pathlib import Path
from colorama import init, Fore, Style
from system_info import system_info
from security_module import security_menu
from windows_update_module import windows_update_menu
from power_tools_module import power_tools_menu
from internet_speed_module import internet_speed_menu
from windows_features_module import windows_features_menu



init(autoreset=True)

ASCII_TEXT = r"""██████╗ ███████╗ █████╗ ███╗   ██╗'███╗   ██╗███████╗███████╗
██╔══██╗██╔════╝██╔══██╗████╗  ██║████╗  ██║██╔════╝██╔════╝
██████╔╝█████╗  ███████║██╔██╗ ██║██╔██╗ ██║█████╗  ███████╗
██╔══██╗██╔══╝  ██╔══██║██║╚██╗██║██║╚██╗██║██╔══╝  ╚════██║
██║  ██║███████╗██║  ██║██║ ╚████║██║ ╚████║███████╗███████║
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚══════╝"""

SUBTITLE = f"{Fore.BLUE}==================== {Fore.RED}DEAN'S CLEANUP KIT {Fore.BLUE}===================={Style.RESET_ALL}"


# ---------------------------------------------------------
# BANNER
# ---------------------------------------------------------
def glow_banner():
    os.system("cls")
    colors = [Fore.RED, Fore.BLUE, Fore.CYAN, Fore.MAGENTA]

    for i in range(12):
        os.system("cls")
        print(colors[i % 4] + ASCII_TEXT + Style.RESET_ALL)
        print(SUBTITLE)
        time.sleep(0.15)

    os.system("cls")
    print(Fore.RED + ASCII_TEXT + Style.RESET_ALL)
    print(SUBTITLE)

    while True:
        c = input(f"{Fore.YELLOW}Press 99 to continue:{Style.RESET_ALL} ")
        if c.strip() == "99":
            break
        print(f"{Fore.RED}Invalid input. Type 99.{Style.RESET_ALL}")


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------
def main_menu():
    os.system("cls")
    print(f"{Fore.BLUE}==================== {Fore.RED}MAIN MENU {Fore.BLUE}===================={Style.RESET_ALL}\n")

    print(f"{Fore.CYAN}1.{Style.RESET_ALL} Files")
    print(f"{Fore.CYAN}2.{Style.RESET_ALL} System Information")
    print(f"{Fore.CYAN}3.{Style.RESET_ALL} Windows Security")
    print(f"{Fore.CYAN}4.{Style.RESET_ALL} Windows Update")
    print(f"{Fore.CYAN}6.{Style.RESET_ALL} Power Tools")
    print(f"{Fore.CYAN}7.{Style.RESET_ALL} Internet Speed Tools")
    print(f"{Fore.CYAN}8.{Style.RESET_ALL} Windows Features")

    print(f"{Fore.CYAN}5.{Style.RESET_ALL} Exit\n")

    c = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ")

    if c == "1":
        files_menu()
    elif c == "2":
        system_info()
    elif c == "3":
        security_menu()
    elif c == "4":
        windows_update_menu()
    elif c == "5":
        return "exit"
    elif c == "6":
        power_tools_menu()
    elif c == "7":
        internet_speed_menu()
    elif c == "8":
        windows_features_menu()
    else:
        input("Invalid. Press Enter...")





# ---------------------------------------------------------
# FILES MENU
# ---------------------------------------------------------
def files_menu():
    os.system("cls")
    print(f"{Fore.BLUE}==================== {Fore.RED}FILES MENU {Fore.BLUE}===================={Style.RESET_ALL}\n")

    print(f"{Fore.CYAN}1.{Style.RESET_ALL} Normal Cleanup")
    print(f"{Fore.CYAN}2.{Style.RESET_ALL} Deep Clean Mode")
    print(f"{Fore.CYAN}3.{Style.RESET_ALL} Back\n")

    c = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ")

    if c == "1":
        run_normal_cleanup()
    elif c == "2":
        run_deep_clean()
    elif c == "3":
        return
    else:
        input("Invalid. Enter...")
        files_menu()


# ---------------------------------------------------------
# PROGRESS BAR
# ---------------------------------------------------------
def progress_bar(name):
    print(f"{Fore.CYAN}{name}{Style.RESET_ALL}")
    for i in range(1, 21):
        bar = "█" * i + "-" * (20 - i)
        print(f"[{bar}] {i * 5}%", end="\r")
        time.sleep(0.05)
    print()


# ---------------------------------------------------------
# SAFE DELETE
# ---------------------------------------------------------
def safe_delete(path):
    deleted = 0
    if not path.exists():
        return 0

    try:
        items = list(path.iterdir())
    except:
        return 0

    for item in items:
        try:
            if item.is_file():
                try:
                    os.remove(item)
                    deleted += 1
                except:
                    pass
            else:
                try:
                    shutil.rmtree(item, ignore_errors=True)
                    deleted += 1
                except:
                    pass
        except:
            pass

    return deleted


# ---------------------------------------------------------
# NORMAL CLEANUP
# ---------------------------------------------------------
def run_normal_cleanup():
    os.system("cls")
    print(f"{Fore.RED}Running Normal Cleanup...{Style.RESET_ALL}")

    user_temp = os.getenv("TEMP") or os.getenv("TMP")

    paths = {
        "Windows Temp": Path("C:/Windows/Temp"),
        "User Temp": Path(user_temp),
        "Prefetch": Path("C:/Windows/Prefetch")
    }

    results = {}

    for n, p in paths.items():
        progress_bar(f"Cleaning {n}...")
        results[n] = safe_delete(p)

    progress_bar("Emptying Recycle Bin...")

    try:
        flags = 0x1 | 0x2 | 0x4
        ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, flags)
        results["Recycle Bin"] = "Emptied"
    except:
        results["Recycle Bin"] = "Skipped"

    print(f"{Fore.GREEN}Normal Cleanup Complete!{Style.RESET_ALL}\n")

    for k, v in results.items():
        print(k, ":", v)

    input("\nPress Enter...")
    files_menu()


# ---------------------------------------------------------
# DEEP CLEAN
# ---------------------------------------------------------
def run_deep_clean():
    os.system("cls")
    print(f"{Fore.RED}Running DEEP CLEAN MODE...{Style.RESET_ALL}")

    user_temp = os.getenv("TEMP") or os.getenv("TMP")
    user = os.getenv("USERPROFILE")

    paths = {
        "Windows Temp": Path("C:/Windows/Temp"),
        "User Temp": Path(user_temp),
        "Prefetch": Path("C:/Windows/Prefetch"),
        "SoftwareDistribution": Path("C:/Windows/SoftwareDistribution/Download"),
        "Windows Update Cache": Path("C:/Windows/SoftwareDistribution"),
        "Crash Dumps": Path("C:/Windows/Minidump"),
        "Delivery Optimization": Path("C:/Windows/SoftwareDistribution/DeliveryOptimization"),
        "WER Logs": Path("C:/ProgramData/Microsoft/Windows/WER"),
        "Old Installers": Path("C:/Windows/Installer"),
        "Chrome Cache": Path(user + "/AppData/Local/Google/Chrome/User Data/Default/Cache"),
        "Edge Cache": Path(user + "/AppData/Local/Microsoft/Edge/User Data/Default/Cache"),
        "Firefox Cache": Path(user + "/AppData/Local/Mozilla/Firefox/Profiles"),
        "Windows Logs": Path("C:/Windows/Logs")
    }

    results = {}

    for n, p in paths.items():
        progress_bar(f"Deep Cleaning {n}...")
        results[n] = safe_delete(p)

    progress_bar("Emptying Recycle Bin...")

    try:
        flags = 0x1 | 0x2 | 0x4
        ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, flags)
        results["Recycle Bin"] = "Emptied"
    except:
        results["Recycle Bin"] = "Skipped"

    print(f"{Fore.GREEN}DEEP CLEAN COMPLETE!{Style.RESET_ALL}\n")

    for k, v in results.items():
        print(k, ":", v)

    input("\nPress Enter...")
    files_menu()


# ---------------------------------------------------------
# PROGRAM LOOP
# ---------------------------------------------------------
def run_program():
    glow_banner()
    while True:
        result = main_menu()
        if result == "exit":
            os.system("cls")
            print(f"{Fore.GREEN}Thanks for using Dean's Cleanup Tool!{Style.RESET_ALL}")
            break


# ---------------------------------------------------------
# START
# ---------------------------------------------------------
if __name__ == "__main__":
    run_program()
