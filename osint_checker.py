import requests
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = f"""
{Fore.CYAN}
 ██████╗ ███████╗██╗███╗   ██╗████████╗
██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
██║   ██║███████╗██║██╔██╗ ██║   ██║
██║   ██║╚════██║██║██║╚██╗██║   ██║
╚██████╔╝███████║██║██║ ╚████║   ██║
 ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝

██╗   ██╗███████╗███████╗██████╗
██║   ██║██╔════╝██╔════╝██╔══██╗
██║   ██║███████╗█████╗  ██████╔╝
██║   ██║╚════██║██╔══╝  ██╔══██╗
╚██████╔╝███████║███████╗██║  ██║
 ╚═════╝ ╚══════╝╚══════╝╚═╝  ╚═╝
"""

print(BANNER)

username = input(f"{Fore.YELLOW}Enter username to investigate: ")

sites = {
    "GitHub": f"https://github.com/{username}",
    "Reddit": f"https://www.reddit.com/user/{username}",
    "TikTok": f"https://www.tiktok.com/@{username}",
    "Instagram": f"https://www.instagram.com/{username}",
}

print(f"\n{Fore.CYAN}Checking username across platforms...\n")

for site, url in sites.items():
    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print(f"{Fore.GREEN}[FOUND] {site}: {url}")
        else:
            print(f"{Fore.RED}[NOT FOUND] {site}")

    except requests.exceptions.RequestException:
        print(f"{Fore.YELLOW}[ERROR] Could not connect to {site}")

print(Style.RESET_ALL)