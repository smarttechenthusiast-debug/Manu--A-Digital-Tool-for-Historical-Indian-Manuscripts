
# ManuscriptMate: Grantha, Modi and Brahmi transliteration mapper
# Supports Roman/IAST and Devanagari (Marathi/Hindi) input.

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

SCRIPTS = {
    "grantha": {
        "vowels": {
            "a":"𑌅", "ā":"𑌆", "i":"𑌇", "ī":"𑌈",
            "u":"𑌉", "ū":"𑌊", "ṛ":"𑌋", "ṝ":"𑍠",
            "ḷ":"𑌌", "ḹ":"𑍡", "e":"𑌏", "ai":"𑌐",
            "o":"𑌓", "au":"𑌔"
        },
        "matras": {
            "ā":"𑌾", "i":"𑌿", "ī":"𑍀", "u":"𑍁",
            "ū":"𑍂", "ṛ":"𑍃", "ṝ":"𑍄", "ḷ":"𑍢",
            "ḹ":"𑍣", "e":"𑍇", "ai":"𑍈", "o":"𑍋", "au":"𑍗"
        },
        "consonants": {
            "k":"𑌕","kh":"𑌖","g":"𑌗","gh":"𑌘","ṅ":"𑌙",
            "c":"𑌚","ch":"𑌛","j":"𑌜","jh":"𑌝","ñ":"𑌞",
            "ṭ":"𑌟","ṭh":"𑌠","ḍ":"𑌡","ḍh":"𑌢","ṇ":"𑌣",
            "t":"𑌤","th":"𑌥","d":"𑌦","dh":"𑌧","n":"𑌨",
            "p":"𑌪","ph":"𑌫","b":"𑌬","bh":"𑌭","m":"𑌮",
            "y":"𑌯","r":"𑌰","l":"𑌲","v":"𑌵",
            "ś":"𑌶","ṣ":"𑌷","s":"𑌸","h":"𑌹","ḻ":"𑌴"
        },
        "virama":"𑍍", "anusvara":"𑌂", "visarga":"𑌃",
        "digits": dict(zip("0123456789", "𑍦𑍧𑍨𑍩𑍪𑍫𑍬𑍭𑍮𑍯"))
    },
    "modi": {
        "vowels": {
            "a":"𑘀","ā":"𑘁","i":"𑘂","ī":"𑘃","u":"𑘄","ū":"𑘅",
            "ṛ":"𑘆","ṝ":"𑘇","ḷ":"𑘈","ḹ":"𑘉","e":"𑘊","ai":"𑘋",
            "o":"𑘌","au":"𑘍"
        },
        "matras": {
            "ā":"𑘰","i":"𑘱","ī":"𑘲","u":"𑘳","ū":"𑘴","ṛ":"𑘵",
            "ṝ":"𑘶","ḷ":"𑘷","ḹ":"𑘸","e":"𑘹","ai":"𑘺","o":"𑘻","au":"𑘼"
        },
        "consonants": {
            "k":"𑘎","kh":"𑘏","g":"𑘐","gh":"𑘑","ṅ":"𑘒",
            "c":"𑘓","ch":"𑘔","j":"𑘕","jh":"𑘖","ñ":"𑘗",
            "ṭ":"𑘘","ṭh":"𑘙","ḍ":"𑘚","ḍh":"𑘛","ṇ":"𑘜",
            "t":"𑘝","th":"𑘞","d":"𑘟","dh":"𑘠","n":"𑘡",
            "p":"𑘢","ph":"𑘣","b":"𑘤","bh":"𑘥","m":"𑘦",
            "y":"𑘧","r":"𑘨","l":"𑘩","v":"𑘪",
            "ś":"𑘫","ṣ":"𑘬","s":"𑘭","h":"𑘮","ḻ":"𑘯"
        },
        "virama":"𑘿", "anusvara":"𑘽", "visarga":"𑘾",
        "digits": dict(zip("0123456789", "𑙐𑙑𑙒𑙓𑙔𑙕𑙖𑙗𑙘𑙙"))
    },
    "brahmi": {
        "vowels": {
            "a":"𑀅","ā":"𑀆","i":"𑀇","ī":"𑀈","u":"𑀉","ū":"𑀊",
            "ṛ":"𑀋","ṝ":"𑀌","ḷ":"𑀍","ḹ":"𑀎","e":"𑀏","ai":"𑀐",
            "o":"𑀑","au":"𑀒"
        },
        "matras": {
            "ā":"𑀸","i":"𑀺","ī":"𑀻","u":"𑀼","ū":"𑀽","ṛ":"𑀾",
            "ṝ":"𑀿","ḷ":"𑁀","ḹ":"𑁁","e":"𑁂","ai":"𑁃","o":"𑁄","au":"𑁅"
        },
        "consonants": {
            "k":"𑀓","kh":"𑀔","g":"𑀕","gh":"𑀖","ṅ":"𑀗",
            "c":"𑀘","ch":"𑀙","j":"𑀚","jh":"𑀛","ñ":"𑀜",
            "ṭ":"𑀝","ṭh":"𑀞","ḍ":"𑀟","ḍh":"𑀠","ṇ":"𑀡",
            "t":"𑀢","th":"𑀣","d":"𑀤","dh":"𑀥","n":"𑀦",
            "p":"𑀧","ph":"𑀨","b":"𑀩","bh":"𑀪","m":"𑀫",
            "y":"𑀬","r":"𑀭","l":"𑀮","v":"𑀯",
            "ś":"𑀰","ṣ":"𑀱","s":"𑀲","h":"𑀳","ḻ":"𑀴"
        },
        "virama":"𑁆", "anusvara":"𑀁", "visarga":"𑀂",
        "digits": dict(zip("0123456789", "𑁦𑁧𑁨𑁩𑁪𑁫𑁬𑁭𑁮𑁯"))
    }
}

ALIASES = {
    "aa":"ā", "ii":"ī", "uu":"ū", "~n":"ṅ", "~s":"ś",
    ".t":"ṭ", ".th":"ṭh", ".d":"ḍ", ".dh":"ḍh", ".n":"ṇ",
    ".s":"ṣ", ".l":"ḷ", "ri":"ṛ", "rri":"ṝ", "li":"ḷ",
    "lli":"ḹ", "ng":"ṅ", "ny":"ñ"
}

def normalize(text):
    text = text.lower()
    for old, new in sorted(ALIASES.items(), key=lambda item: len(item[0]), reverse=True):
        text = text.replace(old, new)
    return text

def convert(text, script_name):
    if script_name not in SCRIPTS:
        raise ValueError("script_name must be grantha, modi, or brahmi")

    # Convert Devanagari input to IAST first.
    if any('\u0900' <= ch <= '\u097F' for ch in text):
        text = transliterate(
            text,
            sanscript.DEVANAGARI,
            sanscript.IAST
        )

    s = SCRIPTS[script_name]
    vowels, consonants = s["vowels"], s["consonants"]
    tokens = sorted(set(vowels) | set(consonants), key=len, reverse=True)
    src = normalize(text)

    out, i = [], 0

    while i < len(src):
        ch = src[i]

        if ch.isspace():
            out.append(ch)
            i += 1
            continue

        if ch.isdigit():
            out.append(s["digits"].get(ch, ch))
            i += 1
            continue

        if ch == "ṃ":
            out.append(s["anusvara"])
            i += 1
            continue

        if ch == "ḥ":
            out.append(s["visarga"])
            i += 1
            continue

        token = next((t for t in tokens if src.startswith(t, i)), None)

        if token is None:
            out.append(ch)
            i += 1
            continue

        if token in consonants:
            out.append(consonants[token])
            i += len(token)

            next_vowel = next(
                (v for v in sorted(vowels, key=len, reverse=True)
                 if src.startswith(v, i)),
                None
            )

            if next_vowel:
                if next_vowel != "a":
                    out.append(s["matras"][next_vowel])
                i += len(next_vowel)
            else:
                next_consonant = next(
                    (c for c in sorted(consonants, key=len, reverse=True)
                     if src.startswith(c, i)),
                    None
                )
                if next_consonant:
                    out.append(s["virama"])
                elif i < len(src) and src[i] == "_":
                    out.append(s["virama"])
                    i += 1
        else:
            out.append(vowels[token])
            i += len(token)

    return "".join(out)

def main():
    print("ManuscriptMate - Grantha / Modi / Brahmi")
    print("Enter Roman, Marathi or Hindi text.")
    text = input("Enter text: ")

    print("GRANTHA:", convert(text, "grantha"))
    print("MODI:   ", convert(text, "modi"))
    print("BRAHMI: ", convert(text, "brahmi"))

if __name__ == "__main__":
    main()
