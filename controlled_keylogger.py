"""
    Controlled Keylogger (Demo)
    ---------------------------
    This script demonstrates the basic idea behind logging user input in a
    controlled environment. Because capturing global keystrokes without
    consent can be illegal and unethical, this example only logs input
    provided to the script via the standard input. It appends each line to
    `keylog.txt`. To stop logging, press Ctrl+C.

    Usage:
        python controlled_keylogger.py
    """

    import datetime


    def main():
        print('Controlled Keylogger (Demo)')
        print('Type lines of text. They will be logged to keylog.txt. Press Ctrl+C to stop.')
        with open('keylog.txt', 'a', encoding='utf-8') as log_file:
            try:
                while True:
                    line = input()
                    timestamp = datetime.datetime.now().isoformat()
                    log_file.write(f'[{timestamp}] {line}
')
            except KeyboardInterrupt:
                print('
Logging stopped.')


    if __name__ == '__main__':
        main()
