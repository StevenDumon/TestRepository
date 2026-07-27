# Source - https://stackoverflow.com/a/39452138
# Posted by qubodup, modified by community. See post 'Timeline' for change history
# Retrieved 2026-07-27, License - CC BY-SA 4.0

# define color RED
CRED = '\033[41m'
# CRED = '\033[91m'
# define end printing in color
CEND = '\033[0m'

def printText(text):
    print(CRED + text + CEND)
