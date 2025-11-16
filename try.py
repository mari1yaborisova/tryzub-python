import os

# ASCII-шаблоны тризуба разного размера
ASCII_TRYZUB = {
    5: [
        "  █  ",
        " █ █ ",
        "█████",
        " █ █ ",
        " █ █ "
    ],
    7: [
        "   █   ",
        "  █ █  ",
        " █   █ ",
        "███████",
        " █   █ ",
        "  █ █  ",
        "   █   "
    ],
    9: [
        "    █    ",
        "   █ █   ",
        "  █   █  ",
        " █     █ ",
        "█████████",
        " █     █ ",
        "  █   █  ",
        "   █ █   ",
        "    █    "
    ]
}

def print_ascii_tryzub(size=7, color=""):
    if size not in ASCII_TRYZUB:
        size = 7
    lines = ASCII_TRYZUB[size]
    if color:
        print(f"\033[{color}m", end="")
    for line in lines:
        print(line.center(40))
    if color:
        print("\033[0m")

def generate_svg_tryzub(size=200, color="#0057B7", stroke="#FFD700", filename="tryzub.svg"):
    scale = size // 100
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{size}" height="{size}" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <path d="M45 10 L40 35 L35 35 L45 10 M55 10 L60 35 L65 35 L55 10 
           M35 35 Q30 40 30 50 L30 70 Q30 80 40 80 L60 80 Q70 80 70 70 L70 50 Q70 40 65 35 L60 35"
        fill="{color}" stroke="{stroke}" stroke-width="{2*scale}"/>
  <text x="50" y="90" font-family="Arial" font-size="{8*scale}" fill="{stroke}" text-anchor="middle">
    УКРАЇНА
  </text>
</svg>'''
    with open(filename, "w", encoding="utf-8") as f:
        f.write(svg)
    return os.path.abspath(filename)

def main():
    print("ГЕНЕРАТОР ТРИЗУБА — СИМВОЛ УКРАЇНИ")
    print("1. ASCII-арт | 2. SVG-файл")
    choice = input("Виберіть (1/2): ").strip()
    
    if choice == "1":
        size = input("Розмір (5,7,9): ").strip()
        size = 7 if size not in ["5","9"] else int(size)
        color = input("Колір (yellow=33, blue=34): ").strip()
        color = f"1;{color}" if color in ["33","34"] else ""
        print_ascii_tryzub(size, color)
    else:
        size = int(input("Розмір SVG (100-500): ") or "200")
        size = max(100, min(500, size))
        color = input("Колір заливки (#0057B7): ").strip() or "#0057B7"
        stroke = input("Колір обводки (#FFD700): ").strip() or "#FFD700"
        filename = input("Ім'я файлу (tryzub.svg): ").strip() or "tryzub.svg"
        path = generate_svg_tryzub(size, color, stroke, filename)
        print(f"Тризуб збережено: {path}")

if __name__ == "__main__":
    main()
