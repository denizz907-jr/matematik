import matematik,math
from colorama import Fore

matematik.faktoriyel(100)
print(Fore.GREEN,matematik.ucgenalan(10,7))
print(Fore.LIGHTYELLOW_EX,math.cos(30))
kenar = int(input("Karenin kenar uzunluğunu girin: "))
print(matematik.karenin_alani(kenar))
