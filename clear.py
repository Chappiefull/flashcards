from os import system, name

def show_banner():
    banner = """
    ____ __              __                            __
   / __// /____ _ _____ / /_   _____ ____ _ _____ ____/ /_____
  / /_ / // __ `// ___// __ \\ / ___// __ `// ___// __  // ___/
 / __// // /_/ /(__  )/ / / // /__ / /_/ // /   / /_/ /(__  )
/_/  /_/ \\__,_//____//_/ /_/ \\___/ \\__,_//_/    \\__,_//____/

    """
    print(banner)

clear0 = lambda: system('cls' if name == 'nt' else 'clear')

def clear():
    clear0()
    show_banner()
