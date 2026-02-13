"""Logger utility with colored output"""
from colorama import init, Fore, Style
import sys

init(autoreset=True)

class Logger:
    """Colored logging utility"""
    
    def __init__(self, verbose=False, debug=False):
        self.verbose = verbose
        self.debug_mode = debug
    
    def info(self, message):
        if self.verbose:
            print(f"{Fore.CYAN}[*]{Style.RESET_ALL} {message}")
    
    def success(self, message):
        print(f"{Fore.GREEN}[+]{Style.RESET_ALL} {message}")
    
    def warning(self, message):
        print(f"{Fore.YELLOW}[!]{Style.RESET_ALL} {message}")
    
    def error(self, message):
        print(f"{Fore.RED}[-]{Style.RESET_ALL} {message}", file=sys.stderr)
    
    def critical(self, message):
        print(f"{Fore.RED}{Style.BRIGHT}[!!]{Style.RESET_ALL} {message}")
    
    def debug(self, message):
        if self.debug_mode:
            print(f"{Fore.MAGENTA}[DEBUG]{Style.RESET_ALL} {message}")
    
    def banner(self, text):
        print(f"\n{Fore.RED}{text}{Style.RESET_ALL}\n")
