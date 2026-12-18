# DJ BENI MUSIC APP 🎵
print("=== DJ BENI MUSIC 🎵 ===")
print("Karibu kwenye Playlist ya DJ BENI!")

def soma():
    try:
        with open("playlist.txt", "r") as f:
            return [line.strip().split("|") for line in f if "|" in line]
    except:
        return []

def hifadhi(nyimbo):
    with open("playlist.txt", "w") as f:
        for n in nyimbo:
            f.write("|".join(n) + "\n")

while True:
    print("\n--- DJ MENU ---")
    print("1. Ongeza Wimbo")
    print("2. Ona Playlist")
    print("3. Tafuta Wimbo")
    print("4. Cheza Wimbo 🎵")
    print("5. Futa Wimbo")
    print("6. Toka")
    chaguo = input("Chagua (1-6): ")

    if chaguo == "1":
        jina = input("Jina la wimbo: ")
        msanii = input("Msanii: ")
        aina = input("Aina (Bongo / Amapiano / HipHop / Singeli): ")
        with open("playlist.txt", "a") as f:
            f.write(f"{jina}|{msanii}|{aina}\n")
        print(f"✅ {jina} - {msanii} imeongezwa!")

    elif chaguo == "2":
        nyimbo = soma()
        if not nyimbo:
            print("Playlist iko tupu! Ongeza wimbo kwanza!")
        else:
            for i, n in enumerate(nyimbo, 1):
                print(f"{i}. {n[0]} - {n[1]} | {n[2]}")

    elif chaguo == "3":
        jina = input("Tafuta wimbo / msanii: ").lower()
        nyimbo = soma()
        found = [n for n in nyimbo if jina in n[0].lower() or jina in n[1].lower()]
        if found:
            for n in found:
                print(f"✅ Mepatikana: {n[0]} - {n[1]} | {n[2]}")
        else:
            print("❌ Haujapatikana!")

    elif chaguo == "4":
        nyimbo = soma()
        if not nyimbo:
            print("Hakuna wimbo wa kucheza!")
        else:
            for i, n in enumerate(nyimbo, 1):
                print(f"{i}. {n[0]} - {n[1]}")
            try:
                num = int(input("Chagua namba ya kucheza: ")) - 1
                w = nyimbo[num]
                print(f"\n🎵🎵🎵 SASA INACHEZA 🎵🎵🎵")
                print(f"🎤 {w[0]} - {w[1]}")
                print(f"🎶 Aina: {w[2]}")
                print(f"🔥 DJ BENI LIVE! 🔥")
            except:
                print("Namba si sahihi!")

    elif chaguo == "5":
        jina = input("Jina la kufuta: ").lower()
        nyimbo = soma()
        wapya = [n for n in nyimbo if jina not in n[0].lower()]
        hifadhi(wapya)
        print("✅ Imefutwa!" if len(wapya) != len(nyimbo) else "❌ Haujapatikana!")

    elif chaguo == "6":
        print("Asante! DJ BENI OUT! 🎵🔥")
        break
    else:
        print("Chagua 1 hadi 6 tu!")

d