import os, time, datetime
from colorama import Fore, Style, init
init(autoreset=True)

LOG_FILE = "speedtest_log.txt"

def _try_import_speedtest():
    try:
        import speedtest
        return speedtest
    except ImportError:
        return None

def _save_result(ping, download, upload):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{ts} | Ping: {ping:.2f} ms | Down: {download:.2f} Mbps | Up: {upload:.2f} Mbps\n"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line)
    except:
        pass

def _print_bar(label, value, max_value, color):
    width = 30
    ratio = min(value / max_value, 1.0) if max_value > 0 else 0
    filled = int(width * ratio)
    bar = "█" * filled + "-" * (width - filled)
    print(f"{color}{label:<8}{Style.RESET_ALL} [{bar}] {value:.2f}")

def run_speedtest():
    os.system("cls")
    print(f"{Fore.RED}=== INTERNET SPEED TEST ==={Style.RESET_ALL}\n")

    speedtest = _try_import_speedtest()
    if speedtest is None:
        print(f"{Fore.YELLOW}The 'speedtest-cli' module is not installed.{Style.RESET_ALL}")
        print("Install it with:")
        print(f"{Fore.CYAN}pip install speedtest-cli{Style.RESET_ALL}\n")
        input("Press Enter to return...")
        return

    try:
        print("Initializing speedtest...")
        st = speedtest.Speedtest()
        st.get_servers([])
        st.get_best_server()
        print("Running download test...")
        down_bps = st.download()
        print("Running upload test...")
        up_bps = st.upload()
        ping = st.results.ping
    except Exception as e:
        print(f"{Fore.RED}Speedtest failed:{Style.RESET_ALL} {e}")
        input("\nPress Enter to return...")
        return

    download_mbps = down_bps / 1_000_000
    upload_mbps = up_bps / 1_000_000

    os.system("cls")
    print(f"{Fore.RED}=== INTERNET SPEED TEST RESULTS ==={Style.RESET_ALL}\n")
    print(f"{Fore.CYAN}Ping:     {Style.RESET_ALL}{ping:.2f} ms")
    print(f"{Fore.CYAN}Download: {Style.RESET_ALL}{download_mbps:.2f} Mbps")
    print(f"{Fore.CYAN}Upload:   {Style.RESET_ALL}{upload_mbps:.2f} Mbps\n")

    _print_bar("Ping", ping, 200, Fore.MAGENTA)
    _print_bar("Down", download_mbps, 500, Fore.GREEN)
    _print_bar("Up", upload_mbps, 100, Fore.BLUE)

    _save_result(ping, download_mbps, upload_mbps)

    print(f"\n{Fore.GREEN}Result saved to {LOG_FILE}.{Style.RESET_ALL}")
    input("\nPress Enter to return...")

def view_history():
    os.system("cls")
    print(f"{Fore.RED}=== SPEEDTEST HISTORY ==={Style.RESET_ALL}\n")
    if not os.path.isfile(LOG_FILE):
        print("No history found yet.\n")
        input("Press Enter to return...")
        return
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = f.read().strip()
    except:
        data = ""
    if not data:
        print("History file is empty.\n")
    else:
        print(data)
    input("\nPress Enter to return...")

def clear_history():
    os.system("cls")
    print(f"{Fore.RED}=== CLEAR SPEEDTEST HISTORY ==={Style.RESET_ALL}\n")
    if os.path.isfile(LOG_FILE):
        try:
            os.remove(LOG_FILE)
            print(f"{Fore.GREEN}History cleared.{Style.RESET_ALL}")
        except:
            print(f"{Fore.RED}Failed to clear history.{Style.RESET_ALL}")
    else:
        print("No history file found.")
    input("\nPress Enter to return...")

def internet_speed_menu():
    while True:
        os.system("cls")
        print(f"{Fore.BLUE}==================== {Fore.RED}INTERNET SPEED TOOLS {Fore.BLUE}===================={Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}1.{Style.RESET_ALL} Run Speed Test")
        print(f"{Fore.CYAN}2.{Style.RESET_ALL} View Speed Test History")
        print(f"{Fore.CYAN}3.{Style.RESET_ALL} Clear Speed Test History")
        print(f"{Fore.CYAN}4.{Style.RESET_ALL} Back\n")

        c = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ")

        if c == "1":
            run_speedtest()
        elif c == "2":
            view_history()
        elif c == "3":
            clear_history()
        elif c == "4":
            break
        else:
            input("Invalid option. Press Enter...")
