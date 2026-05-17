import os
import subprocess
from colorama import Fore, Style, init

init(autoreset=True)

# Common Windows optional features (DISM feature names)
FEATURES = {
    "1": ("NetFx3", ".NET Framework 3.5"),
    "2": ("Microsoft-Hyper-V-All", "Hyper-V (All Components)"),
    "3": ("TelnetClient", "Telnet Client"),
    "4": ("Microsoft-Windows-Subsystem-Linux", "Windows Subsystem for Linux (WSL)"),
    "5": ("Containers-DisposableClientVM", "Windows Sandbox"),
    "6": ("Microsoft-Windows-Subsystem-Linux", "WSL (Duplicate entry for clarity)"),
    "7": ("MediaPlayback", "Media Features (Media Playback)"),
    "8": ("OpenSSH.Client~~~~0.0.1.0", "OpenSSH Client"),
    "9": ("OpenSSH.Server~~~~0.0.1.0", "OpenSSH Server"),
}


def _run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode(errors="ignore")
    except subprocess.CalledProcessError as e:
        return e.output.decode(errors="ignore")
    except Exception as e:
        return str(e)


def _pause():
    input(f"\n{Fore.YELLOW}Press Enter to return...{Style.RESET_ALL}")


def _check_feature_state(feature_name):
    cmd = f'dism /online /Get-FeatureInfo /FeatureName:{feature_name}'
    out = _run(cmd)
    state = "Unknown"
    for line in out.splitlines():
        if "State :" in line:
            state = line.split(":", 1)[1].strip()
            break
    return state, out


def _enable_feature(feature_name, display_name):
    os.system("cls")
    print(f"{Fore.RED}=== ENABLE WINDOWS FEATURE ==={Style.RESET_ALL}\n")
    print(f"{Fore.CYAN}Feature:{Style.RESET_ALL} {display_name} ({feature_name})\n")

    print("Enabling feature... This may take a while.\n")
    cmd = f'dism /online /Enable-Feature /FeatureName:{feature_name} /All /NoRestart'
    out = _run(cmd)
    print(out)

    if "The operation completed successfully" in out:
        print(f"\n{Fore.GREEN}Feature enabled successfully (restart may be required).{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.RED}Failed to enable feature or operation incomplete.{Style.RESET_ALL}")

    _pause()


def _disable_feature(feature_name, display_name):
    os.system("cls")
    print(f"{Fore.RED}=== DISABLE WINDOWS FEATURE ==={Style.RESET_ALL}\n")
    print(f"{Fore.CYAN}Feature:{Style.RESET_ALL} {display_name} ({feature_name})\n")

    print("Disabling feature... This may take a while.\n")
    cmd = f'dism /online /Disable-Feature /FeatureName:{feature_name} /NoRestart'
    out = _run(cmd)
    print(out)

    if "The operation completed successfully" in out:
        print(f"\n{Fore.GREEN}Feature disabled successfully (restart may be required).{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.RED}Failed to disable feature or operation incomplete.{Style.RESET_ALL}")

    _pause()


def _list_features():
    os.system("cls")
    print(f"{Fore.RED}=== WINDOWS OPTIONAL FEATURES (COMMON) ==={Style.RESET_ALL}\n")

    for key, (fname, dname) in FEATURES.items():
        state, _ = _check_feature_state(fname)
        color = Fore.GREEN if "Enabled" in state else (Fore.YELLOW if "Disabled" in state else Fore.MAGENTA)
        print(f"{Fore.CYAN}{key}.{Style.RESET_ALL} {dname} {Style.RESET_ALL}- {color}{state}{Style.RESET_ALL}")

    print("\nNote: This is a curated list of common features, not the full DISM list.")
    _pause()


def _feature_action_menu():
    while True:
        os.system("cls")
        print(f"{Fore.RED}=== WINDOWS FEATURE CONTROL ==={Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}Select a feature to manage:{Style.RESET_ALL}\n")

        for key, (fname, dname) in FEATURES.items():
            state, _ = _check_feature_state(fname)
            color = Fore.GREEN if "Enabled" in state else (Fore.YELLOW if "Disabled" in state else Fore.MAGENTA)
            print(f"{Fore.CYAN}{key}.{Style.RESET_ALL} {dname} {Style.RESET_ALL}- {color}{state}{Style.RESET_ALL}")

        print(f"\n{Fore.CYAN}B.{Style.RESET_ALL} Back\n")

        choice = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ").strip().upper()

        if choice == "B":
            break

        if choice not in FEATURES:
            input("Invalid option. Press Enter...")
            continue

        feature_name, display_name = FEATURES[choice]
        state, _ = _check_feature_state(feature_name)

        os.system("cls")
        print(f"{Fore.RED}=== MANAGE FEATURE ==={Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}Feature:{Style.RESET_ALL} {display_name} ({feature_name})")
        print(f"{Fore.CYAN}Current State:{Style.RESET_ALL} {state}\n")

        print(f"{Fore.CYAN}1.{Style.RESET_ALL} Enable")
        print(f"{Fore.CYAN}2.{Style.RESET_ALL} Disable")
        print(f"{Fore.CYAN}3.{Style.RESET_ALL} Back\n")

        action = input(f"{Fore.YELLOW}Select an action:{Style.RESET_ALL} ").strip()

        if action == "1":
            _enable_feature(feature_name, display_name)
        elif action == "2":
            _disable_feature(feature_name, display_name)
        elif action == "3":
            continue
        else:
            input("Invalid option. Press Enter...")


def windows_features_menu():
    while True:
        os.system("cls")
        print(f"{Fore.RED}==================================================")
        print(f"   ⚠ ADMIN PRIVILEGES REQUIRED ⚠")
        print(f"=================================================={Style.RESET_ALL}")
        print(f"{Fore.YELLOW}You MUST run this tool as Administrator to enable or disable Windows features.")
        print(f"If you are not running as admin, these operations WILL fail.{Style.RESET_ALL}\n")

        print(f"{Fore.BLUE}==================== {Fore.RED}WINDOWS FEATURES {Fore.BLUE}===================={Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}1.{Style.RESET_ALL} View Common Optional Features")
        print(f"{Fore.CYAN}2.{Style.RESET_ALL} Enable/Disable a Feature")
        print(f"{Fore.CYAN}3.{Style.RESET_ALL} Back\n")

        c = input(f"{Fore.YELLOW}Select an option:{Style.RESET_ALL} ").strip()

        if c == "1":
            _list_features()
        elif c == "2":
            _feature_action_menu()
        elif c == "3":
            break
        else:
            input("Invalid option. Press Enter...")
