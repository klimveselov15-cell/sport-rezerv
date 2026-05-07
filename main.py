import random

# Исходные данные (инвентарь)
inventory = {
    "Basketbols": 10,
    "Volejbols": 8,
    "Florbols": 15
}

def reserve_item():
    print("--- Sport-Rezerv Sistēma ---")
    user_id = input("Ievadiet lietotāja ID: ")
    print("Pieejamās kategorijas:", list(inventory.keys()))
    
    category = input("Izvēlieties kategoriju: ")
    
    if category in inventory:
        amount = int(input(f"Cik priekšmetu nepieciešams? (Pieejams: {inventory[category]}): "))
        
        if amount <= inventory[category]:
            # Алгоритм проверки и обработки
            inventory[category] -= amount
            unique_code = f"SR-{random.randint(1000, 9999)}"
            print(f"\nRezervācija apstiprināta!")
            print(f"Jūsu unikālais kods: {unique_code}")
            print(f"Atlikums {category}: {inventory[category]}")
        else:
            print("\nKļūda: Nepietiekams inventāra skaits!")
    else:
        print("\nKļūda: Kategorija nav atrasta!")

reserve_item()
