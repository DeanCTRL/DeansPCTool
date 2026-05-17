import os,subprocess
from colorama import Fore,Style,init
init(autoreset=True)

def run(cmd):
    try:
        out=subprocess.check_output(cmd,shell=True,stderr=subprocess.STDOUT).decode(errors="ignore")
        return out.strip()
    except:return ""

def last_update():
    os.system("cls")
    print(f"{Fore.RED}=== WINDOWS UPDATE STATUS ==={Style.RESET_ALL}\n")
    info=run('powershell -command "Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 1 | Format-Table -AutoSize"')
    print(info if info else "No update info available.\n")
    input("Enter to return...");windows_update_menu()

def scan_updates():
    os.system("cls")
    print(f"{Fore.RED}=== SCAN FOR UPDATES ==={Style.RESET_ALL}\n")
    print("Requesting Windows to scan for updates...\n")
    run("UsoClient StartScan")
    print("Scan triggered via Windows Update.")
    input("Enter to return...");windows_update_menu()

def download_install():
    os.system("cls")
    print(f"{Fore.RED}=== DOWNLOAD + INSTALL UPDATES ==={Style.RESET_ALL}\n")
    print("Requesting Windows to download and install available updates...\n")
    run("UsoClient StartDownload")
    run("UsoClient StartInstall")
    print("Download/Install triggered via Windows Update.")
    input("Enter to return...");windows_update_menu()

def open_settings():
    os.system("cls")
    print(f"{Fore.RED}=== OPEN WINDOWS UPDATE SETTINGS ==={Style.RESET_ALL}\n")
    print("Opening Windows Update settings window...\n")
    run("start ms-settings:windowsupdate")
    input("Enter to return...");windows_update_menu()

def open_devicemanager():
    os.system("cls")
    print(f"{Fore.RED}=== DRIVER MANAGEMENT ==={Style.RESET_ALL}\n")
    print("Opening Device Manager for driver updates...\n")
    run("devmgmt.msc")
    input("Enter to return...");windows_update_menu()

def run_redistributables():
    os.system("cls")
    print(f"{Fore.RED}=== MICROSOFT REDISTRIBUTABLES ==={Style.RESET_ALL}\n")
    base=os.path.join(os.path.dirname(__file__),"redist")
    if not os.path.isdir(base):
        print("No 'redist' folder found next to this script.")
        print("Create a 'redist' folder and drop your VC++/runtime installers there.\n")
        input("Enter to return...");return windows_update_menu()
    files=[f for f in os.listdir(base) if f.lower().endswith(".exe")]
    if not files:
        print("No .exe installers found in 'redist' folder.\n")
        input("Enter to return...");return windows_update_menu()
    print("Available redistributable installers:\n")
    for i,f in enumerate(files,1):
        print(f"{i}. {f}")
    print("\n0. Back\n")
    c=input("Select installer to run: ")
    if c=="0":return windows_update_menu()
    try:
        idx=int(c)-1
        if idx<0 or idx>=len(files):raise ValueError
        path=os.path.join(base,files[idx])
        print(f"\nLaunching: {files[idx]}\n")
        subprocess.Popen(f'"{path}"',shell=True)
    except:
        print("Invalid selection.")
    input("Enter to return...");windows_update_menu()

def windows_update_menu():
    os.system("cls")
    print(f"{Fore.RED}=== WINDOWS UPDATE MENU ==={Style.RESET_ALL}\n")
    print("1. View last installed update")
    print("2. Scan for Windows updates")
    print("3. Download + install updates")
    print("4. Open Windows Update settings")
    print("5. Open Device Manager (drivers)")
    print("6. Run redistributable installers (redist folder)")
    print("7. Back\n")
    c=input("Select: ")
    if c=="1":last_update()
    elif c=="2":scan_updates()
    elif c=="3":download_install()
    elif c=="4":open_settings()
    elif c=="5":open_devicemanager()
    elif c=="6":run_redistributables()
    elif c=="7":return
    else:
        input("Invalid. Enter...")
        windows_update_menu()
