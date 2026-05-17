import os, subprocess
from colorama import Fore, Style, init
init(autoreset=True)

def run(cmd):
    try:
        out = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode(errors="ignore")
        return out.strip()
    except:
        return ""

def warn():
    print(f"{Fore.RED}WARNING:{Style.RESET_ALL} Disabling security features can expose your system to risks.")
    print("Only disable these if you fully understand the consequences.\n")
    c = input("Type YES to continue: ")
    return c.strip().upper() == "YES"

def triple_warn():
    print(f"{Fore.RED}CRITICAL WARNING:{Style.RESET_ALL} You are about to disable ALL Windows security protections.")
    print("This includes Firewall, Defender, SmartScreen, Tamper Protection, and Windows Update.\n")
    c1 = input("Type YES to continue: ")
    if c1.strip().upper() != "YES": return False
    c2 = input("Type YES AGAIN to confirm: ")
    if c2.strip().upper() != "YES": return False
    c3 = input("FINAL CONFIRMATION — type DISABLE ALL: ")
    return c3.strip().upper() == "DISABLE ALL"

def check_status():
    os.system("cls")
    print(f"{Fore.RED}=== WINDOWS SECURITY STATUS ==={Style.RESET_ALL}\n")

    rt = run("powershell -command \"(Get-MpPreference).DisableRealtimeMonitoring\"")
    rtp = "Enabled" if rt == "False" else "Disabled"

    fw = run("powershell -command \"(Get-NetFirewallProfile).Enabled\"")
    fw_status = "Enabled" if "True" in fw else "Disabled"

    sm = run("powershell -command \"(Get-ItemProperty -Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -Name SmartScreenEnabled).SmartScreenEnabled\"")
    sm_status = "Enabled" if sm.lower() in ["warn", "requireadmin"] else "Disabled"

    tp = run("powershell -command \"(Get-MpComputerStatus).IsTamperProtected\"")
    tp_status = "Enabled" if "True" in tp else "Disabled"

    vd = run("powershell -command \"(Get-MpComputerStatus).AntivirusSignatureLastUpdated\"")
    vd_status = vd if vd else "Unknown"

    wu = run("powershell -command \"(Get-Service wuauserv).Status\"")
    wu_status = "Running" if "Running" in wu else "Stopped"

    print(f"{Fore.CYAN}Real-Time Protection:{Style.RESET_ALL} {rtp}")
    print(f"{Fore.CYAN}Firewall:{Style.RESET_ALL} {fw_status}")
    print(f"{Fore.CYAN}SmartScreen:{Style.RESET_ALL} {sm_status}")
    print(f"{Fore.CYAN}Tamper Protection:{Style.RESET_ALL} {tp_status}")
    print(f"{Fore.CYAN}Virus Definitions Updated:{Style.RESET_ALL} {vd_status}")
    print(f"{Fore.CYAN}Windows Update Service:{Style.RESET_ALL} {wu_status}\n")

    input("Press Enter to return...")
    security_menu()

def toggle_realtime():
    if not warn():
        input("Cancelled. Enter...")
        return security_menu()
    rt = run("powershell -command \"(Get-MpPreference).DisableRealtimeMonitoring\"")
    if rt == "False":
        run("powershell -command \"Set-MpPreference -DisableRealtimeMonitoring $true\"")
    else:
        run("powershell -command \"Set-MpPreference -DisableRealtimeMonitoring $false\"")
    input("Toggled. Enter...")
    security_menu()

def toggle_firewall():
    if not warn():
        input("Cancelled. Enter...")
        return security_menu()
    fw = run("powershell -command \"(Get-NetFirewallProfile).Enabled\"")
    if "True" in fw:
        run("powershell -command \"Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False\"")
    else:
        run("powershell -command \"Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled True\"")
    input("Toggled. Enter...")
    security_menu()

def toggle_smartscreen():
    if not warn():
        input("Cancelled. Enter...")
        return security_menu()
    sm = run("powershell -command \"(Get-ItemProperty -Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -Name SmartScreenEnabled).SmartScreenEnabled\"")
    if sm.lower() in ["warn", "requireadmin"]:
        run("powershell -command \"Set-ItemProperty -Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -Name SmartScreenEnabled -Value Off\"")
    else:
        run("powershell -command \"Set-ItemProperty -Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -Name SmartScreenEnabled -Value Warn\"")
    input("Toggled. Enter...")
    security_menu()

def toggle_tamper():
    if not warn():
        input("Cancelled. Enter...")
        return security_menu()
    tp = run("powershell -command \"(Get-MpComputerStatus).IsTamperProtected\"")
    if "True" in tp:
        run("powershell -command \"Set-MpPreference -DisableTamperProtection $true\"")
    else:
        run("powershell -command \"Set-MpPreference -DisableTamperProtection $false\"")
    input("Toggled. Enter...")
    security_menu()

def toggle_updates():
    if not warn():
        input("Cancelled. Enter...")
        return security_menu()
    wu = run("powershell -command \"(Get-Service wuauserv).Status\"")
    if "Running" in wu:
        run("powershell -command \"Stop-Service wuauserv -Force\"")
        run("powershell -command \"Set-Service wuauserv -StartupType Disabled\"")
    else:
        run("powershell -command \"Set-Service wuauserv -StartupType Automatic\"")
        run("powershell -command \"Start-Service wuauserv\"")
    input("Toggled. Enter...")
    security_menu()

def disable_all():
    if not triple_warn():
        input("Cancelled. Enter...")
        return security_menu()

    run("powershell -command \"Set-MpPreference -DisableRealtimeMonitoring $true\"")
    run("powershell -command \"Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False\"")
    run("powershell -command \"Set-ItemProperty -Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -Name SmartScreenEnabled -Value Off\"")
    run("powershell -command \"Set-MpPreference -DisableTamperProtection $true\"")
    run("powershell -command \"Stop-Service wuauserv -Force\"")
    run("powershell -command \"Set-Service wuauserv -StartupType Disabled\"")

    input("ALL security features disabled. Enter...")
    security_menu()

def security_menu():
    os.system("cls")
    print(f"{Fore.RED}=== WINDOWS SECURITY MENU ==={Style.RESET_ALL}\n")
    print("1. Check Security Status")
    print("2. Toggle Real-Time Protection")
    print("3. Toggle Firewall")
    print("4. Toggle SmartScreen")
    print("5. Toggle Tamper Protection")
    print("6. Toggle Windows Update Service")
    print("7. DISABLE ALL SECURITY (Dangerous)")
    print("8. Back\n")
    c = input("Select: ")
    if c == "1": check_status()
    elif c == "2": toggle_realtime()
    elif c == "3": toggle_firewall()
    elif c == "4": toggle_smartscreen()
    elif c == "5": toggle_tamper()
    elif c == "6": toggle_updates()
    elif c == "7": disable_all()
    elif c == "8": return
    else:
        input("Invalid. Enter...")
        security_menu()

