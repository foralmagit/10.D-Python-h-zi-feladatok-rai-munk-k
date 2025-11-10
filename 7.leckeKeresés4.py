szoveg = input("Adjon meg egy szöveget: ").lower()

maganhangzok = "aáeéiíoóöőuúüű"

print("\n--- Eredmények ---")

for mgh in maganhangzok:
    db = 0
    helyek = []
    
    for index, betu in enumerate(szoveg):
        if betu == mgh:
            db += 1
            helyek.append(str(index + 1))
            
    if db > 0:
        print(f"A(z) '{mgh}' magánhangzó előfordult a szövegben."
        f"  Darabszám: {db}"
       f"  Hely(ek): {', '.join(helyek)}")
    else:
        print(f"A(z) '{mgh}' magánhangzó nem fordult elő a szövegben.")
        
    print("-" * 20)