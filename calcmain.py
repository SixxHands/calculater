import curses

def main(stdscr):
    # Turn off cursor blinking
    curses.curs_set(0)
    # Get terminal size
    max_y, max_x = stdscr.getmaxyx()
    
    # Define keypad layout
    keys = [
        '7', '8', '9', '/',
        '4', '5', '6', '*',
        '1', '2', '3', '-',
        'C', '0', '=', '+'
    ]
    
    # Initialize position
    pos_x = 2
    pos_y = 2
    selected_key = 0
    input_string = ''
    
    # Function to draw the keypad
    def draw_menu(stdscr):
        stdscr.clear()
        stdscr.addstr(0, 0, "Terminal Calculator (Press q to exit)")
        for i, key in enumerate(keys):
            y = i // 4
            x = i % 4
            if i == selected_key:
                stdscr.addstr(pos_y + y * 2, pos_x + x * 4, key, curses.A_REVERSE)
            else:
                stdscr.addstr(pos_y + y * 2, pos_x + x * 4, key, curses.A_NORMAL)
        stdscr.addstr(pos_y + 8, pos_x, input_string)
        stdscr.refresh()
    
    # Initialize curses
    stdscr.clear()
    stdscr.refresh()
    curses.cbreak()
    stdscr.keypad(True)
    
    # Initial draw of keypad
    draw_menu(stdscr)
    
    # Input loop
    while True:
        key = stdscr.getch()
        if key == ord('q'): break
        elif key == curses.KEY_UP:
            selected_key -= 4
            if selected_key < 0:
                selected_key = 0
        elif key == curses.KEY_DOWN:
            selected_key += 4
            if selected_key >= len(keys):
                selected_key = len(keys) - 1
        elif key == curses.KEY_LEFT:
            selected_key -= 1
            if selected_key < 0:
                selected_key = 0
        elif key == curses.KEY_RIGHT:
            selected_key += 1
            if selected_key >= len(keys):
                selected_key = len(keys) - 1
        elif key == 10:  # Enter key
            if keys[selected_key] == 'C':  # If 'C' is selected
                input_string = ''
            elif keys[selected_key] == '=':  # If '=' is selected
                # Perform calculation
                try:
                    result = eval(input_string)
                    input_string = str(result)
                except (SyntaxError, ZeroDivisionError):
                    input_string = 'Error'
            else:
                input_string += keys[selected_key]
        draw_menu(stdscr)
    
    # Cleanup
    curses.endwin()

if __name__ == "__main__":
    curses.wrapper(main)
