
# DUKA LA DJ BENI V2 - By DJ BENI
print("=== DUKA LA DJ BENI ===")
print("Karibu!")

def soma_wateja():
    try:
        with open("wateja.txt", "r") as f:
            return [line.strip().split("|") for line in f if "|" in line]
    except:
        return []

def hifadhi(wateja):
    with open("wateja.txt", "w") as f:
        for w in wateja:
            f.write("|".join(w) + "\n")

while True:
    print("\n--- MENU ---")
    print("1. Ongeza Mteja")
    print("2. Ona Wateja Wote")
    print("3. Tafuta Mteja")
    print("4. Futa Mteja")
    print("5. Jumla ya Mauzo")
    print("6. Toka")
    chaguo = input("Chagua (1-6): ")

    if chaguo == "1":
        jina = input("Jina la mteja: ")
        simu = input("Namba ya simu: ")
        bidhaa = input("Alinunua nini?: ")
        bei = input("Bei (Tsh): ")
        with open("wateja.txt", "a") as f:
            f.write(f"{jina}|{simu}|{bidhaa}|{bei}\n")
        print(f"✅ {jina} ameongezwa!")

    elif chaguo == "2":
        wateja = soma_wateja()
        if not wateja:
            print("Hakuna mteja bado!")
        else:
            for w in wateja:
                print(f"- {w[0]} | {w[1]} | {w[2]} | {w[3]} Tsh")

    elif chaguo == "3":
        jina = input("Tafuta jina: ").lower()
        wateja = soma_wateja()
        found = [w for w in wateja if jina in w[0].lower()]
        if found:
            for w in found:
                print(f"✅ Mepatikana: {w[0]} | {w[1]} | {w[2]} | {w[3]} Tsh")
        else:
            print("❌ Hajapatikana!")

    elif chaguo == "4":
        jina = input("Jina la kufuta: ").lower()
        wateja = soma_wateja()
        wapya = [w for w in wateja if jina not in w[0].lower()]
        hifadhi(wapya)
        print("✅ Amefutwa!" if len(wapya) != len(wateja) else "❌ Hajapatikana!")

    elif chaguo == "5":
        wateja = soma_wateja()
        jumla = sum(int(w[3]) for w in wateja if w[3].isdigit())
        print(f"💰 JUMLA YA MAUZO: {jumla} Tsh")
        print(f"👥 WATEJA: {len(wateja)}")

    elif chaguo == "6":
        print("Asante! Kwaheri DJ BENI!")
        break
    else:
        print("Chagua 1 hadi 6 tu!")
