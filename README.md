# calculater

### Enterprise Grade Terminal Arithmetic Platform

![version](https://img.shields.io/badge/version-1.0%20final%20FINAL-blue)
![lines of code](https://img.shields.io/badge/lines%20of%20code-85-brightgreen)
![buttons](https://img.shields.io/badge/buttons-16-orange)
![decimal points](https://img.shields.io/badge/decimal%20points-0-red)
![uptime](https://img.shields.io/badge/uptime-until%20you%20press%20q-yellow)
![eval](https://img.shields.io/badge/idk%20yes%20maybe-critical)

I misspelled calculator when I made this on my laptop during the closing september or december of my... idk what the name of the collage class was but we here making programs with hardware. I adapted my project to be terminal based, to create the enterprise grade terminal arithmetic platform, ***calculater***. I hadn't heard of the spelling checker extension in 2023, so to honor my conversion of this program I haven't changed the anything in the original file since I made the last edit on 4/25/2024 at 4:44 PM.

Calculater is a calculator that runs in your terminal. You move around with the arrow keys, you press enter on "buttons" (the numbers), and it does math. It does this in **85 lines of python**, which is honestly kind of insane when you think about how big the windows calculator is (I didnt check but its probably bigger than 85 lines of high quality sleep deprived collage student python code).

For comedic proposes this readme is longer than the program. Every serious project has a readme thats longer than then the larges file of code, and thats how you know its serious.

---

## Table of Contents

1. [What is Calculater](#what-is-calculater)
2. [Features](#features)
3. [Screenshots](#screenshots)
4. [Installation](#installation)
5. [Quick Start](#quick-start)
6. [Controls](#controls)
7. [Architecture](#architecture)
8. [The Keypad Subsystem](#the-keypad-subsystem)
9. [The Navigation Engine](#claculater-navigation-engine)
10. [The Input Pipeline](#input-pipeline)
11. [The Calculation Backend](#calculation-backend)
12. [The Rendering layer](#the-rendering-layer)
13. [State Management](#state-management)
14. [Error Handling](#error-handling)
15. [Performance](#performance)
16. [Security](#security)
17. [Known Issues](#known-issues)
18. [FAQ](#faq)
19. [Roadmap](#roadmap)
20. [Project History](#project-history)
21. [Contributing](#contributing)
22. [Code of Conduct](#code-of-conduct)
23. [License](#license)
24. [Acknowledgements](#acknowledgements)

---

## What is Calculater?

Calculater is a fully featured\* arithmetic solution in the terminal.

\*Features may not be optional in terms if they work or not at times.

### Project Design Goals

| Goal | Did I do it? |
| :--- | :--- |
| Do Math | Yes |
| Do Math (in a terminal) | Yes |
| Use arrow keys in real time instead of a number pad | Yes |
| Look Cool | Meh, my tui library's display command I made a few months later is better. |
| Support Decimals | No |
| Support Parentheses | Suffer. |
| Not Crash | Eh. |
| Be under 100 lines | Yes, with room to spare for 15 more lines of greatness in the Arithmetic Platforms niche. |

---

## Features

What makes a great product is its features, so as you'd expect a enterprise grade terminal arithmetic platform like ***calculater*** boasts these fantastic features:

- **16 Button Keypad**: With digits 0 through 9, four operators, clear, and the equal sign for doing the actual math. Thats every button you need except the other ones you may need to do more math.
- **Arrow Key Navigation**: Across a 4x4 grid. Idk what else to put here but I gotta fill it up with more words to make it look like a point, and oh look this sentence does that so thats great.
- **Reverse Video Highlighting**: So you can see the button you're on.
- **Live Input Display**: So you can see the math problem. Until you hit enter on "=" and it gives you the result of the problems.
- **One Button Clear**: (`C`) Stop wasting time doing things that need math, and erase your entire equation instead of just one character! With this innovative full clear design, you can spend 50% more time retyping things you already typed once!
- **Instant Results**:
- **Error Detection**: Top of line error handling makes division by zero show `Error` instead of crashing.
- **Result Chaining**: Get a result from a prior equation, like `12`, then navigating to `+`, `3`, and then `=` gives the result of `15`.

---

## Screenshots

Yeah Im not gonna take a screen shot so this is what it should look like.

```
Terminal Calculator (Press q to exit)

  7   8   9   /

  4   5   6   *

  1   2   3   -

  C   0   =   +

  12+30
```

`7` is highlighted when you start because thats where the cursor begins.

after you press `=`:

```
  42
```

Simply Elegant.

---

## Installation

### requirements

| Requirement | Version |
| :--- | :--- |
| A Computer | Anything from 1991 or later |
| Python | 3.`whatever` |
| A terminal | Terminal thats is least 20 spaces wide and 11 rows tall |
| Curses | Comes with python on linux and mac, you will need to install it if you don't have it. |
| windows-curses | Only on windows! |
| A keyboard | Any that has arrow keys and enter |

### Linux / Mac

```bash
git clone <whatever this repo is>
cd calculater
python3 calcmain.py
```

No pip install. No venv and no docker needed. Unless you don't know enough to read the code to try and see if its legit then whatever bro you do you. 

### Windows

Windows doesnt ship curses with python, so you need to install the package:

```powershell
pip install windows-curses
python calcmain.py
```

### Installation Flow

Use your imagination to think of a witty line that I'd put here I'm too busy finding charts from the mermaid docs to paste into this readme later.

```mermaid
flowchart TD
    A[You want to do math, sort of] --> B{What OS?}
    B -->|Linux| C[python3 calcmain.py]
    B -->|Mac| C
    B -->|Windows| D[pip install windows-curses]
    D --> C
    C --> E{Did it open?}
    E -->|Yes!| F[Do math in terminal.]
    E -->|No| G{Is your terminal tiny?}
    G -->|Yes| H[Make it bigger or open on a different screen (for wayland users)]
    H --> C
    G -->|No| I[Open an issue I will not respond to.]
    F --> J[press q]
    J --> K[Congrats you used this program.]
```

---

## Quick Start

1. Run `python calcmain.py` via your standard method.
2. Starting on `7`, press **down** twice to get to `1`.
3. Press **right** once to get to `2`.
4. Press **enter**. The screen should display `12` in the result field.
5. Press **right** twice to go to `-`, then press **down** to go to `+`.
6. Press **enter**. The results field should now show `2+`.
7. Go back to `2`. Press **enter**. the screen shows `2+2`.
8. Go to `=`. Press **enter**.
9. The screen shows `4`.
10. Congrats! You did 2+2 like a math wizard! Go buy yourself some chocolate gold coins and treat yourself for following my instructions.

---

## Controls

| Keys | What they do |
| :--- | :--- |
| `←` `→` `↑` `↓` | Moves the highlighted selector around the keypad |
| `enter` | "Presses" the highlighted button |
| `q` | Kills the program |
| Literally anything else | Nothing. |

Typing via the numbers on your actual keyboard does nothing!

---

## Architecture

Calculater uses a modern single file, single function, closure based architecture.

### High Level Overview

```mermaid
flowchart LR
    subgraph USER[User Layer]
        KB[Keyboard]
        EYES[Your Eyes]
    end

    subgraph CORE[Calculater Arithmetic Core]
        LOOP[Input Loop]
        NAV[Navigation Engine]
        PIPE[Input Pipeline]
        CALC[Calculation Backend]
        DRAW[Rendering Layer `draw_menu`]
    end

    subgraph STATE[State Store]
        SEL[`selected_key`]
        STR[`input_string`]
        KEYS[Keys List]
    end

    subgraph EXT[External Services]
        CURSES[curses]
        EVAL[python eval]
    end

    KB --> CURSES --> LOOP
    LOOP --> NAV --> SEL
    LOOP --> PIPE --> STR
    PIPE --> CALC --> EVAL
    CALC --> STR
    SEL --> DRAW
    STR --> DRAW
    KEYS --> DRAW
    DRAW --> CURSES --> EYES
```

### Module Breakdown

| Module | Lines | Use |
| :--- | :--- | :--- |
| imports | 1 | Importing curses |
| bootstrap | 3-7 | Hiding the cursor, checking terminal size |
| keypad definition | 9 to 15 | Makes the 16 buttons |
| state init | 17-21 | For variables |
| rendering layer | 23-35 | `draw_menu` |
| curses init | 37-41 | cbreak and keypad mode |
| event loop | 46-78 | The whole program basically |
| teardown | 80-81 | `endwin` |
| entrypoint | 83-84 | `curses.wrapper(main)` |

### Codebase Composition

```mermaid
pie title How the 85 Lines make up Calculater.py
    "Event Loop" : 33
    "Rendering" : 13
    "Blank lines and comments" : 17
    "Keypad Definition" : 7
    "State and Setup" : 11
    "Entrypoint and Teardown" : 4
```

### Class Diagram

Calculater has 0 classes. Here is the class diagram anyway for completeness.

```mermaid
classDiagram
    class main {
        +list keys
        +int pos_x
        +int pos_y
        +int selected_key
        +str input_string
        +draw_menu(stdscr)
    }
    class curses {
        +wrapper()
        +curs_set()
        +cbreak()
        +endwin()
        +A_REVERSE
    }
    class eval {
        +do_literally_anything(str)
    }
    main --> curses : Uses
    main --> eval : Whatever
```

---

## The Keypad Subsystem

The keypad is a flat list of 16 strings laid out in reading order, and I don't have the energy to introduce it in a more exuberant way:

```python
keys = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]
```

Calculater turns a list index into a grid spot with integer division and modulo:

| Index Math | Meaning or what Im hoping it means |
| :--- | :--- |
| `y = i // 4` | Which row? |
| `x = i % 4` | Which column? |
| `pos_y + y * 2` | Screen row |
| `pos_x + x * 4` | Screen column |

The layout is data driven, obviously since I love being data driven (even from the beginning!).

### Keypad Map

```mermaid
block-beta
    columns 4
    k0["7 (0)"] k1["8 (1)"] k2["9 (2)"] k3["/ (3)"]
    k4["4 (4)"] k5["5 (5)"] k6["6 (6)"] k7["* (7)"]
    k8["1 (8)"] k9["2 (9)"] k10["3 (10)"] k11["- (11)"]
    k12["C (12)"] k13["0 (13)"] k14["= (14)"] k15["+ (15)"]
```

Yep.

---

## CLaculater Navigation Engine

The navigation engine is the most advanced part of calculater. It moves `selected_key` around via the arrow keys.

| Key | Intended Operation | Things that it makes happen |
| :--- | :--- | :--- |
| Up | `selected_key -= 4` | Below 0 becomes 0 |
| Down | `selected_key += 4` | 16 or more becomes 15 |
| Left | `selected_key -= 1` | Below 0 becomes 0 |
| Right | `selected_key += 1` | 16 or more becomes 15 |

### Navigation State Machine

Here's some more programmer lingo I know that Im trying to flex.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Seven: Program starts
    Seven --> Eight: Right
    Eight --> Seven: Left
    Eight --> Seven: Up
    Seven --> Four: Down
    Four --> Seven: Up
    Four --> One: Down
    One --> C: Down
    C --> Zero: Right
    Zero --> Plus: Down
    Zero --> Equals: Right
    Equals --> Plus: Right
    Plus --> Plus: Right
    Plus --> Plus: Down
    Seven --> Seven: Left
    Seven --> Seven: Up
```

This diagram only shows 15 of the 64 possible transitions. I just needed a reason to use this diagram so here it is.

---

## Input Pipeline

When you press enter, the input pipeline choses how the highlighted item gets used.

```mermaid
flowchart TD
    ENTER[Enter pressed, key == 10] --> WHICH{Which button?}
    WHICH -->|C| CLEAR[input_string = empty]
    WHICH -->|=| CALC[Send to calculation backend]
    WHICH -->|anything else| APPEND[input_string += button]
    CLEAR --> REDRAW[draw_menu]
    CALC --> REDRAW
    APPEND --> REDRAW
```

There is no validation on append. you can type `+++***///` and it will happily build that string for you. When you press `=` and it says `Error`, skill issue.

---

## Calculation Backend

The calculation backend is one line:

```python
result = eval(input_string)
```

### Full Equals Sequence

```mermaid
sequenceDiagram
    actor U as USER
    participant L as input loop
    participant S as input_string
    participant E as eval
    participant D as draw_menu

    U->>L: Presses enter on =
    L->>S: read "12/4"
    L->>E: eval("12/4")
    alt It worked
        E-->>L: 3.0
        L->>S: input_string = "3.0"
    else SyntaxError
        E-->>L: SyntaxError
        L->>S: input_string = "Error"
    else ZeroDivisionError
        E-->>L: ZeroDivisionError
        L->>S: input_string = "Error"
    end
    L->>D: Redraw
    D-->>U: Shows the answer
```

### Math Behavior Reference

| You Type | Result | Why |
| :--- | :--- | :--- |
| `2+2` | `4` | Math |
| `2+3*4` | `14` | Order of operations (native feature to Caculater) |
| `12/4` | `3.0` | `/` always gives a float |
| `7/0` | `Error` | Division by zero preventative measures so you can continue calculater-ing |
| `5+` | `Error` | Syntax error is |
| `9**2` | `81` | `**` is power in python |
| `7//2` | `3` | `//` is floor division |
| `05` | `Error` | A bug, as leading zeros in python are a syntax error |
| (nothing) | `Error` | eval of an empty string is a syntax error |

---

## The Rendering Layer

`draw_menu` clears the whole screen and redraws everything every time any key is pressed.

```mermaid
flowchart TD
    START[draw_menu called] --> CLR[stdscr.clear]
    CLR --> TITLE[Draw title on row 0]
    TITLE --> LOOPK{For each of 16 keys}
    LOOPK -->|selected| REV[Draw with A_REVERSE]
    LOOPK -->|not selected| NORM[Draw with A_NORMAL]
    REV --> LOOPK
    NORM --> LOOPK
    LOOPK -->|Done| INPUT[draw input_string on row 10]
    INPUT --> REF[stdscr.refresh]
```

### Screen Layout

| Row | Content |
| :--- | :--- |
| 0 | title |
| 1 | nothing |
| 2 | `7 8 9 /` |
| 4 | `4 5 6 *` |
| 6 | `1 2 3 -` |
| 8 | `C 0 = +` |
| 10 | Your inputs or result |

---

## State Management

Calculater uses a centralized state store, which is four local variables.

| Variable | Type | Starts as | What you see |
| :--- | :--- | :--- | :--- |
| `selected_key` | int | `0` | Which button is highlighted |
| `input_string` | str | `''` | What youve typed |
| `pos_x` | int | `2` | Keypad left offset |
| `pos_y` | int | `2` | Keypad top offset |

There is also `max_y, max_x` which gets the terminal size and is never used again.

### input_string Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Empty
    Empty --> Building: Press a digit or an operator
    Building --> Building: Press more buttons
    Building --> Empty: Press C
    Building --> Result: Press = and it works
    Building --> Error: Press = and it doesnt work
    Empty --> Error: Press = on nothing
    Result --> Building: Keep typing
    Result --> Empty: Press C
    Error --> Empty: Press C
    Error --> Cursed: Press a digit
    Cursed --> Crash: Press =
    Crash --> [*]
```

You might be wondering what `Cursed` is. See [Known Issues](#known-issues).

---

## Error Handling

Calculater handles these two exceptions:

- `SyntaxError`
- `ZeroDivisionError`

AI would just swallow them, so you know I made it.

---

## Performance

| Operation | Time |
| :--- | :--- |
| Startup | Instant |
| Moving the selection | Instant |
| Adding two numbers | Instant |
| Adding two very large numbers | Instant |
| Navigating to the `+` button | 2 to 5 seconds at least |

### Memory Usage

Idk

---

## Security

Calculater runs `eval()` on user input. In any other industry standard project that would be a giant red flag.

The threat model for Calculater is:

```mermaid
flowchart LR
    A[Attacker] --> B{Can they type letters?}
    B -->|No| C[They can only do math]
    C --> D[Worst case: Attacker tries to compute a really big number]
    D --> E[9**9**9 Freezes it for a while]
    E --> F[I guess thats a DOS attack]
    F --> G[On your own computer]
    G --> H[Congrats, you are the attacker!]
```

---

## Known Issues

### The Error5 Crash

If you get `Error` on the screen and then press a digit instead of `C`, the string becomes something like `Error5`. IF you then press `=`, eval tries to find a variable called `Error5`, which doesnt exist, and throws a `NameError`. Thats not one of the two exceptions I made it to catch, so the program crashes.

Known Workaround: press `C` after an error.

### Big Numbers Go Off Screen

IF your answer is wider than your terminal, `addstr` throws an error and it crashes. `9**999` will do in on most terminals or screens. 

Known Workaround: Buy a wider monitor.

### No Decimals

There is no `.` button and there is no easter bunny. You cannot type `2.5`. 

Known Workaround: `5/2` gives `2.5`, and then you can keep doing math with it, so theres your decimals.

### No Negative Numbers

There's no negative button but `-` works at the start, so `-5+3` gives `-2`.

Known Workaround: Don't use negative numbers.

### The Enter Key Breaks on Some Keyboards and Terminals

The program checks for key code `10`. Some terminals send `13` or `curses.KEY_ENTER` for enter.

Known Workaround: Try ctrl+j or buy a different keyboard or don't use this application in those terminals.

### Issue Priority

```mermaid
quadrantChart
    title Known Issues by How Bad They are vs How Likely I Will Fix Them:
    x-axis Won't Fix --> Will Most Likely Never Fix
    y-axis Harmless --> Crashes
    quadrant-1 Could Fix
    quadrant-2 Watch Out
    quadrant-3 Whatever
    quadrant-4 Annoying istg
    Error5 Crash: [0.6, 0.9]
    Big Numbers, Tiny Screen: [0.3, 0.8]
    Terminal Size: [0.2, 0.85]
    No Decimal Button: [0.9, 0.2]
    Enter Key Code: [0.4, 0.45]
    9 to the 9 to the 9: [0.1, 0.6]
```

---

## FAQ

### 1. Whats wrong with python?
I HATE PYTHON.

### 2. ...what.
Now, now, all right, I know that me liking to challenge existing ideas and research sounds bad-

### 3. This seems a little over engineered, and heavy. 
...what.

### 4. Make a real python program before beefing with it.
I have.

### 5. Why is this so long?
Well a lot of people (vibecoders) make stuff thats like the smallest amendments to something in python and make a mile long readme. A lot of the stuff I keep see online are like minimal with like this massive readme that is for something that does nothing much and has lots of issues. I don't need AI to make issues or half finished programs I can just dig up anything I made in '22-'23. Also I needed to figure out how markdown files work for future projects a little better so this was partly a learning experience (copying and pasting mermaid chart types and editing them).

---

## Roadmap

```mermaid
gantt
    title Calculater Roadmap
    dateFormat YYYY-MM-DD
    axisFormat %b %Y

    section Modification after whatever I turned in
    v1.0 Whatever it was I did     :done, v1, 2024-04-25, 1d
    the long silence               :done, quiet, 2024-04-26, 2026-12-10
    this readme                    :done, readme, 2026-12-11, 1d

    section v1.1 stability that I'll never do because this is in python.
    catch NameError (Error5 fix)   :v11a, 2027-01-01, 7d
    use max_y and max_x for real   :v11b, after v11a, 7d
    accept enter key 13 too        :v11c, after v11b, 3d

    section v2.0 features that will not happen
    decimal point button           :v2a, after v11c, 14d
    backspace                       :v2b, after v2a, 7d
    parentheses buttons            :v2c, after v2b, 14d
    real expression parser no eval :v2d, after v2c, 30d

    section v3.0that will also never happen
    rust rewrite                   :crit, v3a, after v2d, 60d
    history panel                  :v3b, after v3a, 14d
    scientific mode                :v3c, after v3b, 30d
```

### Rust Port

At some point this becomes `calculater-rs` and uses ratatui and has a proper tokenizer and recursive descent parser and the binary is like 400kb and starts in 2ms. It will be like 900 lines and do the exact same thing, same bugs and I wont fix a single thing its just in rust.

---

## Project History

```mermaid
gitGraph
    commit id: ""
```

There was no git repo. There were no branches. And I don't remember if I turned this in on time.

---

## Contributing

Don't.

### Rules for Contribution

1. Don't rename it to calculator.
2. Don't make Edits.
3. Don't submit PRs.
4. If you fix the Error5 crash, do it on your own fork.
5. No electron.

---

## Code of Conduct

Its a calculator. Are you SERIOUSLY STILL READING THIS???

---

## License

MIT

---

## Acknowledgements

- **Python**, for having `eval`
- **Curses**
- **The `A_REVERSE` attribute**, the real mvp of the ui
- **The number 4**, which shows up in this program like 8 times
- **You**, for reading this far.
- **The number 5**, it appeared a few times in this readme.
- **The number 2**, for being equated in the demonstration above.

<p align="center">Woah you can center lines on readme markdowns thats cool.</p>

<p align="center"><img src="assets/important-system-file.png" alt="bleh" width="400"></p>
