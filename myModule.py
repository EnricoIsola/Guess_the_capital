import sys
# Define variables
#---------------------
ASCII_ART = r"""
 __        __   _                          _    ____                _         _                _            ___ 
 \ \      / /__| | ___ ___  _ __ ___   ___| |  |  _ \ ___  __ _  __| |_   _  | |_ ___    _ __ | | __ _ _   |__ \
  \ \ /\ / / _ \ |/ __/ _ \| '_ ` _ \ / _ \ |  | |_) / _ \/ _` |/ _` | | | | | __/ _ \  | '_ \| |/ _` | | | |/ /
   \ V  V /  __/ | (_| (_) | | | | | |  __/_|  |  _ <  __/ (_| | (_| | |_| | | || (_) | | |_) | | (_| | |_| |_| 
    \_/\_/ \___|_|\___\___/|_| |_| |_|\___(_)  |_| \_\___|\__,_|\__,_|\__, |  \__\___/  | .__/|_|\__,_|\__, (_) 
                                                                      |___/             |_|            |___/    
"""
Win = r"""
 __   __                     _       _ 
 \ \ / /__  _   _  __      _(_)_ __ | |
  \ V / _ \| | | | \ \ /\ / / | '_ \| |
   | | (_) | |_| |  \ V  V /| | | | |_|
   |_|\___/ \__,_|   \_/\_/ |_|_| |_(_)
                                       
"""
Lost = r"""
  ____   ___  ____  ______   __ __   _____  _   _ ___     _______   _     ___  ____ _____ _ 
 / ___| / _ \|  _ \|  _ \ \ / / \ \ / / _ \| | | ( ) \   / / ____| | |   / _ \/ ___|_   _| |
 \___ \| | | | |_) | |_) \ V /   \ V / | | | | | |/ \ \ / /|  _|   | |  | | | \___ \ | | | |
  ___) | |_| |  _ <|  _ < | |_    | || |_| | |_| |   \ V / | |___  | |__| |_| |___) || | |_|
 |____/ \___/|_| \_\_| \_\|_( )   |_| \___/ \___/     \_/  |_____| |_____\___/|____/ |_| (_)
                            |/                                                              
"""

sorriso = r"""
\(^‿^)/
"""

capitals_europe = [
    ["Albania", "Tirana"],
    ["Andorra", "Andorra la Vella"],
    ["Armenia", "Yerevan"],
    ["Austria", "Vienna"],
    ["Azerbaijan", "Baku"],
    ["Belarus", "Minsk"],
    ["Belgium", "Brussels"],
    ["Bosnia and Herzegovina", "Sarajevo"],
    ["Bulgaria", "Sofia"],
    ["Croatia", "Zagreb"],
    ["Cyprus", "Nicosia"],
    ["Czechia", "Prague"],
    ["Denmark", "Copenhagen"],
    ["Estonia", "Tallinn"],
    ["Finland", "Helsinki"],
    ["France", "Paris"],
    ["Georgia", "Tbilisi"],
    ["Germany", "Berlin"],
    ["Greece", "Athens"],
    ["Hungary", "Budapest"],
    ["Iceland", "Reykjavik"],
    ["Ireland", "Dublin"],
    ["Italy", "Rome"],
    ["Latvia", "Riga"],
    ["Liechtenstein", "Vaduz"],
    ["Lithuania", "Vilnius"],
    ["Luxembourg", "Luxembourg"],
    ["Malta", "Valletta"],
    ["Moldova", "Chișinău"],
    ["Monaco", "Monaco"],
    ["Montenegro", "Podgorica"],
    ["Netherlands", "Amsterdam"],
    ["North Macedonia", "Skopje"],
    ["Norway", "Oslo"],
    ["Poland", "Warsaw"],
    ["Portugal", "Lisbon"],
    ["Romania", "Bucharest"],
    ["Russia", "Moscow"],
    ["San Marino", "San Marino"],
    ["Serbia", "Belgrade"],
    ["Slovakia", "Bratislava"],
    ["Slovenia", "Ljubljana"],
    ["Spain", "Madrid"],
    ["Sweden", "Stockholm"],
    ["Switzerland", "Bern"],
    ["Turkey", "Ankara"],
    ["Ukraine", "Kyiv"],
    ["United Kingdom", "London"],
    ["Vatican City", "Vatican City"]
]

def print_newline(n):
    """Stampa n righe vuote usando sys.stdout.write."""
    for _ in range(n):
        sys.stdout.write("\n")   # scrive un carattere newline
        sys.stdout.flush()       # forza l'output immediato (opzionale)
#End ---------------------------