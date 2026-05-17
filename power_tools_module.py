import os, subprocess, time
from colorama import Fore, Style, init
init(autoreset=True)

def _run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode(errors="ignore").strip()
    except subprocess.CalledProcessError as e:
        return e.output.decode(errors="ignore").strip()
    except:
        return ""

def _pause():
    input(f"\n{Fore.YELLOW}Press Enter to return...{Style.RESET_ALL}")

def restart_explorer():
    os.system("cls")
    print(f"{Fore.RED}=== RESTART EXPLORER ==={Style.RESET_ALL}\n")
    print("Killing explorer.exe...")
    _run("taskkill /f /im explorer.exe")
    time.sleep(1)
    print("Starting explorer.exe...")
    _run("start explorer.exe")
    print(f"\n{Fore.GREEN}Explorer restarted successfully.{Style.RESET_ALL}")
    _pause()

def flush_dns():
    os.system("cls")
    print(f"{Fore.RED}=== FLUSH DNS CACHE ==={Style.RESET_ALL}\n")
    out = _run("ipconfig /flushdns")
    print(out or "Command executed.")
    print(f"\n{Fore.GREEN}DNS cache flushed.{Style.RESET_ALL}")
    _pause()

def reset_winsock():
    os.system("cls")
    print(f"{Fore.RED}=== RESET WINSOCK ==={Style.RESET_ALL}\n")
    out = _run("netsh winsock reset")
    print(out or "Command executed.")
    print(f"\n{Fore.YELLOW}A restart is recommended for changes to take effect.{Style.RESET_ALL}")
    _pause()

def reset_network_stack():
    os.system("cls")
    print(f"{Fore.RED}=== RESET NETWORK STACK ==={Style.RESET_ALL}\n")
    print("Resetting IP stack...")
    out1 = _run("netsh int ip reset")
    print(out1 or "IP reset command executed.")
    print("\nFlushing DNS...")
    out2 = _run("ipconfig /flushdns")
    print(out2 or "DNS flush command executed.")
    print(f"\n{Fore.YELLOW}A restart is recommended for changes to take effect.{Style.RESET_ALL}")
    _pause()

def clear_icon_cache():
    os.system("cls")
    print(f"{Fore.RED}=== CLEAR ICON CACHE ==={Style.RESET_ALL}\n")
    print("Stopping Explorer...")
    _run("taskkill /f /im explorer.exe")
    time.sleep(1)

    paths = [
        r"%LocalAppData%\IconCache.db",
        r"%LocalAppData%\Microsoft\Windows\Explorer\iconcache*"
    ]
    for p in paths:
        cmd = f'del /a /f /q "{p}"'
        _run(cmd)

    print("Starting Explorer...")
    _run("start explorer.exe")
    print(f"\n{Fore.GREEN}Icon cache cleared and Explorer restarted.{Style.RESET_ALL}")
    _pause()

def clear_thumbnail_cache():
    os.system("cls")
    print(f"{Fore.RED}=== CLEAR THUMBNAIL CACHE ==={Style.RESET_ALL}\n")
    paths = [
        r"%LocalAppData%\Microsoft\Windows\Explorer\thumbcache_*.db"
    ]
    for p in paths:
        cmd = f'del /a /f /q "{p}"'
        _run(cmd)

    print(f"{Fore.GREEN}Thumbnail cache cleared.{Style.RESET_ALL}")
    _pause()

def rebuild_font_cache():
    os.system("cls")
    print(f"{Fore.RED}=== REBUILD FONT CACHE ==={Style.RESET_ALL}\n")
    print("Stopping Windows Font Cache Service...")
    _run("net stop FontCache")
    time.sleep(1)
    print("Deleting font cache files...")
    _run(r'del /a /f /q "%WinDir%\ServiceProfiles\LocalService\AppData\Local\FontCache\*.*"')
    print("Starting Windows Font Cache Service...")
    _run("net start FontCache")
    print(f"\n{Fore.GREEN}Font cache rebuilt.{Style.RESET_ALL}")
    _pause()

def power_tools_menu():
    while True:
        os.system("cls")
        print(f"{Fore.BLUE}==================== {Fore.RED}POWER TOOLS {Fore.BLUE}===================={Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}1.{Style.RESET_ALL} Restart Explorer")
        print(f"{Fore.CYAN}2.{Style.RESET_ALL} Flush DNS Cache")
        print(f"{Fore.CYAN}3.{Style.RESET_ALL} Reset Winsock")
        print(f"{Fore.CYAN}4.{Style.RESET_ALL} Reset Network Stack (IP + DNS)")
        print(f"{Fore.CYAN}5.{Style.RESET_ALL} Clear Icon Cache")
        print(f"{Fore.CYAN}6.{Style.RESET_ALL} Clear Thumbnail Cache")
        print(f"{Fore.CYAN}7.{Style.RESET_ALL} Rebuild Font Cache")
        print(f"{Fore.CYAN}8.{Style.RESET_ALL} Back\n")

        c = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ")

        if c == "1":
            restart_explorer()
        elif c == "2":
            flush_dns()
        elif c == "3":
            reset_winsock()
        elif c == "4":
            reset_network_stack()
        elif c == "5":
            clear_icon_cache()
        elif c == "6":
            clear_thumbnail_cache()
        elif c == "7":
            rebuild_font_cache()
        elif c == "8":
            break
        else:
            input("Invalid option. Press Enter...")
