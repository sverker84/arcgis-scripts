from arcgis.gis import GIS
import yaml
import colorama
from colorama import Fore, Style, init

def load_config(file_path):
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)

def main():
    colorama.init(autoreset=True)

    while True:
        print(Fore.CYAN + "Enter ArcGIS Enterprise connection details:")
        url = input(Fore.YELLOW + "URL: " + Style.RESET_ALL)
        username = input(Fore.YELLOW + "Username: " + Style.RESET_ALL)
        password = input(Fore.YELLOW + "Password: " + Style.RESET_ALL)

        print(Fore.BLUE + "Testing connection...")
        try:
            profile_name = f'{username}@{url[url.find("//")+2:url.find(".")]}'
            gis = GIS(url, username, password, profile=profile_name)
            user = gis.users.me
            if user is not None:
                print(Fore.GREEN + "Connection successful! Logged in as:", user.username)
                break
            else:
                print(Fore.RED + "Login failed. Please try again.")
        except Exception as e:
            print(Fore.RED + f"Error: {e}")
            print(Fore.RED + "Please try again.")

    config_filename = input(Fore.YELLOW + "Enter config file name (default: config.yaml): " + Style.RESET_ALL).strip()
    if not config_filename:
        config_filename = "config.yaml"

    config_data = {'gis_profile': profile_name}
    with open('config.yaml', 'w') as config_file:
        yaml.safe_dump(config_data, config_file)
    print(Fore.GREEN + f"Profile name '{profile_name}' saved to config.yaml.")

        

if __name__ == "__main__":
    main()