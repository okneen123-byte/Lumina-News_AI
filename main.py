import time
import getpass

# ==============================
# Lumina News - Offline Edition
# ==============================

# Benutzerverwaltung (einfach lokal)
users = {}

# Beispiel-News-Datenbank
news_data = {
    "Powi": [
        {
            "title": "Neue Schulreform stärkt Schülerrechte",
            "link": "https://beispiel.de/schulreform",
            "description": "Das Bildungsministerium hat eine neue Reform vorgestellt, die Schülerrechte stärkt. "
                           "Unter anderem sollen Mitbestimmungsgremien erweitert werden. "
                           "Lehrer sollen stärker auf Feedback reagieren. "
                           "Schülervertretungen erhalten mehr Einfluss auf Schulentscheidungen. "
                           "Die Umsetzung soll im kommenden Schuljahr starten.",
            "importance": 5,
            "date": "2025-10-30"
        },
        {
            "title": "Digitalunterricht soll modernisiert werden",
            "link": "https://beispiel.de/digitalunterricht",
            "description": "Viele Schulen planen, digitale Lernmethoden auszubauen. "
                           "Ein neues Programm fördert interaktive Unterrichtsplattformen. "
                           "Schüler sollen besser auf KI-gestützte Lernsysteme vorbereitet werden. "
                           "Das Ziel ist eine moderne und flexible Lernkultur. "
                           "Die Pilotphase startet in 50 Schulen deutschlandweit.",
            "importance": 4,
            "date": "2025-11-01"
        },
        # ... (weitere 8 News folgen)
    ],
    "Wirtschaft": [
        {
            "title": "DAX erreicht neuen Höchststand",
            "link": "https://beispiel.de/dax",
            "description": "Der deutsche Aktienindex DAX hat heute einen neuen Rekordwert erreicht. "
                           "Besonders Technologiewerte sorgten für den Anstieg. "
                           "Analysten sehen eine stabile Entwicklung in den kommenden Wochen. "
                           "Viele Anleger setzen auf nachhaltige Investitionen. "
                           "Die EZB beobachtet die Entwicklung aufmerksam.",
            "importance": 5,
            "date": "2025-10-28"
        },
        # ... weitere 9 News
    ],
    "Politik": [
        {
            "title": "Koalitionsgespräche erreichen entscheidende Phase",
            "link": "https://beispiel.de/koalition",
            "description": "Nach Wochen intensiver Verhandlungen stehen die Koalitionspartner kurz vor einer Einigung. "
                           "Die wichtigsten Streitpunkte betreffen Klima und Finanzen. "
                           "Beide Seiten zeigen Kompromissbereitschaft. "
                           "Ein Abschluss wird noch in dieser Woche erwartet. "
                           "Die Öffentlichkeit verfolgt die Gespräche gespannt.",
            "importance": 5,
            "date": "2025-11-01"
        },
        # ... weitere 9 News
    ],
    "Sport": [
        {
            "title": "Deutschland gewinnt Nations League",
            "link": "https://beispiel.de/nationsleague",
            "description": "Das deutsche Fußballteam hat die Nations League gewonnen. "
                           "Im Finale besiegten sie Frankreich mit 2:1. "
                           "Trainer und Spieler feierten den historischen Sieg. "
                           "Fans im ganzen Land jubelten über die Leistung. "
                           "Analysten sehen ein neues Selbstbewusstsein im Team.",
            "importance": 5,
            "date": "2025-10-31"
        },
        # ... weitere 9 News
    ],
    "Technologie": [
        {
            "title": "Neuer KI-Chip revolutioniert Rechenleistung",
            "link": "https://beispiel.de/ki-chip",
            "description": "Ein neues Halbleiterunternehmen hat einen KI-Chip vorgestellt, "
                           "der 10-mal schneller arbeitet als aktuelle Modelle. "
                           "Der Chip soll vor allem in Rechenzentren eingesetzt werden. "
                           "Forscher sehen darin einen wichtigen Schritt für nachhaltige Technologie. "
                           "Die Markteinführung ist für 2026 geplant.",
            "importance": 5,
            "date": "2025-11-02"
        },
        # ... weitere 9 News
    ],
    "Weltweit": [
        {
            "title": "UNO startet neues Klimaprogramm",
            "link": "https://beispiel.de/uno-klima",
            "description": "Die Vereinten Nationen haben ein globales Programm zur CO₂-Reduktion gestartet. "
                           "Ziel ist es, bis 2030 die Emissionen um 40 Prozent zu senken. "
                           "Mehr als 150 Länder beteiligen sich. "
                           "Experten begrüßen die Initiative als wichtigen Schritt. "
                           "Kritiker fordern jedoch verbindlichere Regeln.",
            "importance": 5,
            "date": "2025-10-29"
        },
        # ... weitere 9 News
    ],
    "Allgemein": [
        {
            "title": "Deutsche Bahn verbessert Pünktlichkeit",
            "link": "https://beispiel.de/bahn",
            "description": "Die Deutsche Bahn meldet eine deutliche Verbesserung ihrer Pünktlichkeitswerte. "
                           "Neue Systeme sollen Verspätungen verringern. "
                           "Kunden zeigen sich vorsichtig optimistisch. "
                           "Der Konzern investiert massiv in Infrastruktur. "
                           "Bis Ende 2026 sollen weitere Verbesserungen folgen.",
            "importance": 3,
            "date": "2025-10-30"
        },
        # ... weitere 9 News
    ]
}


# ==============================
# Funktionen
# ==============================

def register():
    print("\n=== Registrierung ===")
    username = input("Benutzername: ")
    if username in users:
        print("Benutzername existiert bereits.")
        return None
    password = getpass.getpass("Passwort: ")
    users[username] = password
    print("✅ Registrierung erfolgreich!\n")
    return username


def login():
    print("\n=== Login ===")
    username = input("Benutzername: ")
    password = getpass.getpass("Passwort: ")
    if users.get(username) == password:
        print("✅ Login erfolgreich!\n")
        return username
    else:
        print("❌ Falsche Anmeldedaten.\n")
        return None


def show_news(category, sort_by="neueste"):
    if category not in news_data:
        print("Kategorie nicht gefunden.")
        return

    news_list = news_data[category]
    if sort_by == "wichtig":
        news_list = sorted(news_list, key=lambda x: x["importance"], reverse=True)
    else:
        news_list = sorted(news_list, key=lambda x: x["date"], reverse=True)

    print(f"\n📰 {category} - Nachrichten:\n")
    for item in news_list:
        print(f"🧭 {item['title']}")
        print(item['description'])
        print(f"🔗 {item['link']}")
        print(f"📅 Datum: {item['date']} | Wichtigkeit: {item['importance']}\n")


def einstellungen():
    print("\n=== Einstellungen ===")
    print("1. Nach Wichtigkeit sortieren")
    print("2. Nach Neueste zuerst sortieren")
    choice = input("Auswahl (1/2): ")
    if choice == "1":
        return "wichtig"
    else:
        return "neueste"


# ==============================
# Hauptprogramm
# ==============================

def main():
    print("🌐 Willkommen bei Lumina News!")
    user = None
    while not user:
        print("\n1. Login")
        print("2. Registrieren")
        print("3. Beenden")
        choice = input("Auswahl: ")
        if choice == "1":
            user = login()
        elif choice == "2":
            user = register()
        elif choice == "3":
            print("Auf Wiedersehen!")
            return

    sort_mode = "neueste"
    while True:
        print("\n=== Hauptmenü ===")
        print("1. Kategorie auswählen")
        print("2. Einstellungen")
        print("3. Abmelden")
        print("4. Beenden")

        choice = input("Auswahl: ")

        if choice == "1":
            print("\nKategorien: Powi, Wirtschaft, Politik, Sport, Technologie, Weltweit, Allgemein")
            cat = input("Welche Kategorie möchtest du sehen? ").strip()
            show_news(cat, sort_mode)
        elif choice == "2":
            sort_mode = einstellungen()
            print(f"Sortierung geändert zu: {sort_mode}")
        elif choice == "3":
            user = None
            print("Abgemeldet.\n")
            break
        elif choice == "4":
            print("Bis bald bei Lumina News!")
            break
        else:
            print("Ungültige Auswahl.")


if __name__ == "__main__":
    main()
