def SprawdźNawiasy():
    tekst = input()

    open_to_close = {
        '„': '”',
        '»': '«',
        '(': ')'
    }

    close_to_open = {v: k for k, v in open_to_close.items()}

    stos = []

    for ch in tekst:
        if ch in open_to_close:
            stos.append(ch)

        elif ch in close_to_open:
            if not stos:
                print(f"Błąd: napotkano '{ch}' bez otwarcia.")
                return False

            top = stos.pop()
            oczekiwany_close = open_to_close[top]

            if ch != oczekiwany_close:
                print(f"Błąd: oczekiwano '{oczekiwany_close}', a napotkano '{ch}'.")
                return False

    if stos:
        niedomkniete = [open_to_close[o] for o in reversed(stos)]
        pary = [f"{o}{open_to_close[o]}" for o in reversed(stos)]
        print("Błąd: niedomknięte bloki:", ", ".join(pary))
        return False

    return True
