from colorama import Fore,  Style
#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja väljastab selle põhjal tema temperamendi.

#punane --> energiline
#roosa --> romantik
#roheline --> rahulik
#sinine --> keskendunud
#kollane --> särav
#muu --> imeline ükssarvik

color = input("Sisesta oma lemmikvärv:").lower() 

match color:
    case "punane":
        print(Fore.RED + "Sa oled energeline inimene!" + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sa oled romantik!" + Style.RESET_ALL)
    case "roheline":
        print( Fore.GREEN + "Sa oled rahulik inimene!" + Style.RESET_ALL)
    case "sinine":
        print(Fore.LIGHTBLUE_EX + "Sa oled keskendunud inimene!" + Style.RESET_ALL)
    case "kollane":
        print(Fore.LIGHTYELLOW_EX + "Sa oled särav päike!" + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled imeline ükssarvik!" + Style.RESET_ALL)
    