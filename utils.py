import sys
import time

try:
    import msvcrt
except ImportError:
    msvcrt = None
    import termios


def header_printer(title):
    print('-' * 50)
    print(title.upper())
    print('-' * 50)
    time.sleep(1)


def pause():
    if msvcrt:
        # Windows
        while msvcrt.kbhit():
            msvcrt.getch()
    else:
        # Linux / MacOs
        termios.tcflush(sys.stdin, termios.TCIFLUSH)

    while True:
        skip = input("Press Enter to continue...")
        if skip == '':
            break
