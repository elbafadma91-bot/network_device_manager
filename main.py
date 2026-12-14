
devices = []

def add_device():
    print("\n--- Ajouter un équipement ---")

    name = input("Nom de l'équipement : ")
    ip = input("Adresse IP : ")
    device_type = input("Type (Router/Switch/PC) : ")

    device = {
        "name": name,
        "ip": ip,
        "type": device_type
    }

    devices.append(device)

    print("Équipement ajouté avec succès !")


print("Bienvenue dans Network Device Manager!")

print("1. Ajouter un équipement")
print("2. Afficher les équipements")
print("3. Quitter")
print("4. Rechercher un équipement")
print("5. Supprimer un équipement")

choice = input("Choisissez une option : ")

if choice == "1":
    add_device()
