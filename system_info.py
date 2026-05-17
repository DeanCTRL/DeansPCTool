import os,platform,psutil,socket,uuid,subprocess,time,winreg
from colorama import Fore,Style,init
init(autoreset=True)

def get_gpu():
    try:
        path=r"SYSTEM\CurrentControlSet\Control\Video"
        h=winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,path)
        for i in range(0,50):
            try:
                sub=winreg.EnumKey(h,i)
                key=winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,path+"\\"+sub+"\\0000")
                name=winreg.QueryValueEx(key,"DriverDesc")[0]
                if name: return name
            except: pass
        return "Unknown"
    except:return "Unknown"

def get_motherboard():
    try:
        key=winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
            r"HARDWARE\DESCRIPTION\System\BIOS")
        manu=winreg.QueryValueEx(key,"BaseBoardManufacturer")[0]
        prod=winreg.QueryValueEx(key,"BaseBoardProduct")[0]
        return f"{manu} {prod}"
    except:return "Unknown"

def get_public_ip():
    try:
        import urllib.request
        return urllib.request.urlopen("https://api.ipify.org").read().decode()
    except:return "Unavailable"

def get_uptime():return time.time()-psutil.boot_time()
def bytes_to_gb(b):return round(b/1024/1024/1024,2)

def system_info():
    os.system("cls")
    print(f"{Fore.RED}=== SYSTEM INFORMATION ==={Style.RESET_ALL}\n")

    cpu=platform.processor()
    cpu_usage=psutil.cpu_percent(interval=1)
    cores=psutil.cpu_count(logical=False)
    threads=psutil.cpu_count()

    ram=psutil.virtual_memory()
    ram_total=bytes_to_gb(ram.total)
    ram_used=bytes_to_gb(ram.used)
    ram_free=bytes_to_gb(ram.available)

    gpu=get_gpu()
    mobo=get_motherboard()

    disk=psutil.disk_usage("C:/")
    disk_total=bytes_to_gb(disk.total)
    disk_used=bytes_to_gb(disk.used)
    disk_free=bytes_to_gb(disk.free)

    hostname=socket.gethostname()
    local_ip=socket.gethostbyname(hostname)
    public_ip=get_public_ip()
    mac=':'.join(['{:02x}'.format((uuid.getnode()>>i)&0xff) for i in range(0,48,8)][::-1])

    os_name=platform.system()
    os_ver=platform.version()
    os_rel=platform.release()
    arch=platform.machine()
    uptime=get_uptime()

    try:
        batt=psutil.sensors_battery()
        batt_str=f"{batt.percent}% (Charging)" if batt.power_plugged else f"{batt.percent}%"
    except:batt_str="No Battery"

    print(f"{Fore.CYAN}CPU:{Style.RESET_ALL} {cpu}")
    print(f"{Fore.CYAN}Cores:{Style.RESET_ALL} {cores} Threads:{threads}")
    print(f"{Fore.CYAN}CPU Usage:{Style.RESET_ALL} {cpu_usage}%\n")

    print(f"{Fore.CYAN}RAM Total:{Style.RESET_ALL} {ram_total} GB")
    print(f"{Fore.CYAN}RAM Used:{Style.RESET_ALL} {ram_used} GB")
    print(f"{Fore.CYAN}RAM Free:{Style.RESET_ALL} {ram_free} GB")
    print(f"{Fore.CYAN}RAM Usage:{Style.RESET_ALL} {ram.percent}%\n")

    print(f"{Fore.CYAN}GPU:{Style.RESET_ALL} {gpu}\n")

    print(f"{Fore.CYAN}Motherboard:{Style.RESET_ALL} {mobo}\n")

    print(f"{Fore.CYAN}Disk Total:{Style.RESET_ALL} {disk_total} GB")
    print(f"{Fore.CYAN}Disk Used:{Style.RESET_ALL} {disk_used} GB")
    print(f"{Fore.CYAN}Disk Free:{Style.RESET_ALL} {disk_free} GB")
    print(f"{Fore.CYAN}Disk Usage:{Style.RESET_ALL} {disk.percent}%\n")

    print(f"{Fore.CYAN}Local IP:{Style.RESET_ALL} {local_ip}")
    print(f"{Fore.CYAN}Public IP:{Style.RESET_ALL} {public_ip}")
    print(f"{Fore.CYAN}MAC Address:{Style.RESET_ALL} {mac}\n")

    print(f"{Fore.CYAN}OS:{Style.RESET_ALL} {os_name} {os_rel}")
    print(f"{Fore.CYAN}Version:{Style.RESET_ALL} {os_ver}")
    print(f"{Fore.CYAN}Architecture:{Style.RESET_ALL} {arch}")
    print(f"{Fore.CYAN}Uptime:{Style.RESET_ALL} {round(uptime/3600,2)} hours\n")

    print(f"{Fore.CYAN}Battery:{Style.RESET_ALL} {batt_str}\n")

    input("Press Enter to return...")
