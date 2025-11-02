# -*- coding: utf-8 -*-
"""
Lumina News - saubere Single-File Version
Start: python main.py
Wenn tkinter fehlt, zeigt das Programm eine verständliche Fehlermeldung.
"""

import sys
import os
import json
import hashlib
import webbrowser
from datetime import datetime
from collections import Counter

# --- Robustes Tkinter-Import mit freundlicher Fehlerausgabe ---
try:
    import tkinter as tk
    from tkinter import ttk, messagebox, simpledialog
    from tkinter.scrolledtext import ScrolledText
except Exception as e:
    print("FEHLER: tkinter konnte nicht geladen werden.")
    print("Stelle sicher, dass tkinter installiert ist (bei Linux: sudo apt install python3-tk).")
    print("Fehlerdetails:", e)
    sys.exit(1)

# -----------------------
# Dateipfade für lokale Speicherung
# -----------------------
USERS_FILE = "users.json"
SETTINGS_FILE = "settings.json"

# -----------------------
# Hilfsfunktionen: Dateien sicher laden/speichern
# -----------------------
def ensure_files_exist():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)
    if not os.path.exists(SETTINGS_FILE):
        default = {"theme": "Hell", "sort_mode": "neueste"}
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(default, f, indent=2)

def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def hash_password(password: str, salt: str = "lumina_salt_v1"):
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

# -----------------------
# Offline eingebettete News-Daten (je Kategorie ~10 Einträge)
# Für Kürze hier je Kategorie 5 — du kannst leicht weitere hinzufügen.
# Jeder Artikel: title, link, description (5 Sätze), importance (1-5), date (YYYY-MM-DD)
# -----------------------
NEWS = {
    "Powi": [
        {"title":"Neue Lehrpläne fördern kritisches Denken",
         "link":"https://news.example/powi/lehrplaene",
         "description":"Das Kultusministerium hat Lehrpläne vorgestellt, die kritisches Denken stärken. "
                      "Schüler sollen Medienkompetenz vertiefen. "
                      "Lehrer erhalten Fortbildungen. "
                      "Pilotprojekte starten in 2026. "
                      "Ziel ist bessere Studien- und Berufsvorbereitung.",
         "importance":4, "date":"2025-09-15"},
        {"title":"Digitalunterricht modernisiert",
         "link":"https://news.example/powi/digital",
         "description":"Viele Schulen bekommen verbesserte digitale Ausstattung. "
                      "Neue Plattformen vereinfachen Aufgabenverwaltung. "
                      "Datenschutz und Schulungen sind Teil des Programms. "
                      "Schüler berichten von mehr Interaktivität. "
                      "Pilotregionen beginnen sofort.",
         "importance":4, "date":"2025-10-01"},
        {"title":"Zuschüsse für Schulfahrten erweitert",
         "link":"https://news.example/powi/schulfahrten",
         "description":"Bund und Länder erweitern Zuschüsse für Schulfahrten. "
                      "Teilnahme soll unabhängig vom Einkommen möglich werden. "
                      "Anträge sollen digital vereinfacht werden. "
                      "Kulturelle Angebote profitieren besonders. "
                      "Verbände fordern zusätzliche Mittel für Inklusion.",
         "importance":3, "date":"2025-07-20"},
        {"title":"MINT-Förderprogramm gestartet",
         "link":"https://news.example/powi/mint",
         "description":"Ein Programm fördert MINT-Talente an Schulen. "
                      "Mentoring, Wettbewerbe und Workshops sind geplant. "
                      "Speziell Mädchen sollen motiviert werden. "
                      "Regionale Partnerschaften unterstützen Umsetzung. "
                      "Langfristige Fachkräftesicherung ist Ziel.",
         "importance":4, "date":"2025-05-05"},
        {"title":"Psychische Gesundheit: Beratung ausgebaut",
         "link":"https://news.example/powi/psychisch",
         "description":"Schulen bekommen zusätzliche Beratungsangebote. "
                      "Psychologen und Sozialarbeiter werden eingesetzt. "
                      "Prävention und Peer-Programme sind zentrale Maßnahmen. "
                      "Eltern werden in Erkennung geschult. "
                      "Erste Effekte zeigen sinkende Fehlzeiten.",
         "importance":4, "date":"2025-04-12"},
    ],
    "Wirtschaft": [
        {"title":"Industrieproduktion im Aufschwung",
         "link":"https://news.example/wirtschaft/industrie",
         "description":"Die Industrieproduktion verzeichnet ein moderates Wachstum. "
                      "Maschinenbau und erneuerbare Energien treiben Trends. "
                      "Auftragseingänge aus dem Ausland steigen. "
                      "Analysten warnen vor geopolitischen Risiken. "
                      "Digitalisierung bleibt Investitionsschwerpunkt.",
         "importance":4, "date":"2025-10-20"},
        {"title":"Mittelstand investiert in KI",
         "link":"https://news.example/wirtschaft/ki",
         "description":"Mittelständische Firmen setzen verstärkt auf KI-Lösungen. "
                      "Anwendungen reichen von Automatisierung bis Support. "
                      "Förderprogramme erleichtern Pilotprojekte. "
                      "Datenschutz bleibt zentrale Frage. "
                      "Produktivitätsgewinne werden erwartet.",
         "importance":4, "date":"2025-09-05"},
        {"title":"Arbeitsmarkt robust",
         "link":"https://news.example/wirtschaft/arbeitsmarkt",
         "description":"Die Arbeitslosenquote sank leicht. "
                      "Vor allem IT und Pflege melden Bedarf. "
                      "Gewerkschaften verhandeln Lohnerhöhungen. "
                      "Weiterbildung soll Engpässe mildern. "
                      "Unternehmen suchen qualifiziertes Personal.",
         "importance":3, "date":"2025-08-14"},
        {"title":"Export nach Asien steigt",
         "link":"https://news.example/wirtschaft/export",
         "description":"Exporte in ausgewählte asiatische Märkte nehmen zu. "
                      "Maschinenbau ist besonders gefragt. "
                      "Regionale Vertriebsnetzwerke werden gestärkt. "
                      "Wechselkursentwicklungen bleiben relevant. "
                      "Experten sehen Chancen und Konkurrenz.",
         "importance":3, "date":"2025-05-12"},
        {"title":"Energieeffizienz-Strategien nehmen zu",
         "link":"https://news.example/wirtschaft/energie",
         "description":"Unternehmen investieren in Energieeffizienz. "
                      "Abwärmenutzung und Managementsysteme gewinnen an Bedeutung. "
                      "Förderprogramme unterstützen größere Maßnahmen. "
                      "Kostensenkung und Wettbewerbsfähigkeit sind Treiber. "
                      "Langfristig sinkt der Energieverbrauch.",
         "importance":3, "date":"2025-02-10"},
    ],
    "Politik": [
        {"title":"Koalitionsgespräche in entscheidender Phase",
         "link":"https://news.example/politik/koalition",
         "description":"Verhandlungen nehmen Fahrt auf. "
                      "Kerne sind Klima und Finanzen. "
                      "Kompromisse werden aktiv gesucht. "
                      "Öffentlichkeit beobachtet intensiv. "
                      "Ein Abschluss ist für die nächste Woche möglich.",
         "importance":5, "date":"2025-11-01"},
        {"title":"Transparenzgesetz diskutiert",
         "link":"https://news.example/politik/transparenz",
         "description":"Ein Entwurf stärkt Offenlegung von Lobbykontakten. "
                      "Registries und Berichtspflichten sind vorgesehen. "
                      "Verbände kritisieren Mehraufwand. "
                      "Parlamentarische Debatten sind geplant. "
                      "Zivilgesellschaft begrüßt Initiative.",
         "importance":4, "date":"2025-07-02"},
        {"title":"Datenschutz & KI: Anpassungen im Gespräch",
         "link":"https://news.example/politik/datenschutz",
         "description":"Parlamentarier prüfen Datenschutzanpassungen für KI. "
                      "Balance zwischen Innovation und Schutz ist Thema. "
                      "Experten werden angehört. "
                      "Branchenspezifische Regeln bleiben strittig. "
                      "Entscheidungen werden folgen.",
         "importance":5, "date":"2025-05-19"},
        {"title":"Kommunale Fördermittel verbessert",
         "link":"https://news.example/politik/kommunen",
         "description":"Mittel unterstützen kommunale Infrastruktur und Digitalisierung. "
                      "Ziel ist langfristige Handlungsfähigkeit. "
                      "Regionale Unterschiede bleiben Thema. "
                      "Priorität haben strukturschwache Gebiete. "
                      "Programme starten schrittweise.",
         "importance":3, "date":"2025-10-18"},
        {"title":"Integration: Programme für Arbeitsmarkt",
         "link":"https://news.example/politik/integration",
         "description":"Sprachkurse und Ausbildungskooperationen werden gefördert. "
                      "Ziele sind nachhaltige Integration und Beschäftigung. "
                      "Praxisnahe Trainings unterstützen Teilnehmer. "
                      "Unternehmen beteiligen sich vermehrt. "
                      "Erste Projekte berichten von Erfolgen.",
         "importance":3, "date":"2025-06-25"},
    ],
    "Sport": [
        {"title":"Nationalteam gewinnt Quali-Spiel",
         "link":"https://news.example/sport/qualifikation",
         "description":"Enges Spiel endete mit Sieg. "
                      "Taktische Disziplin zahlte sich aus. "
                      "Trainer lobte Teamleistung. "
                      "Fans feiern optimistisch. "
                      "Nächste Aufgaben folgen bald.",
         "importance":5, "date":"2025-10-31"},
        {"title":"Jugendförderung im Fußball ausgeweitet",
         "link":"https://news.example/sport/nachwuchs",
         "description":"Clubs investieren in Nachwuchsakademien. "
                      "Ziel ist langfristige Talententwicklung. "
                      "Kooperationen mit Schulen stärken Programme. "
                      "Trainer bauen moderne Trainingspläne auf. "
                      "Erfolge zeigen sich in Jugendwettbewerben.",
         "importance":3, "date":"2025-09-12"},
        {"title":"Olympia-Vorbereitung läuft planmäßig",
         "link":"https://news.example/sport/olympia",
         "description":"Athleten zeigen gute Form in Tests. "
                      "Verbesserte Leistungen bei mehreren Disziplinen. "
                      "Trainer optimieren Trainingszyklen. "
                      "Verbände unterstützen intensive Vorbereitung. "
                      "Fans hoffen auf Medaillen.",
         "importance":4, "date":"2025-08-01"},
        {"title":"Tennis: Newcomer triumphiert",
         "link":"https://news.example/sport/tennis",
         "description":"Überraschungssieg sorgt für Aufmerksamkeit. "
                      "Newcomer überzeugte mit Nervenstärke. "
                      "Ranglistenpunkte verbessern Position. "
                      "Trainer loben mentale Stärke. "
                      "Medien berichten breit.",
         "importance":3, "date":"2025-07-18"},
        {"title":"Radsport: Etappensieg verändert Gesamtwertung",
         "link":"https://news.example/sport/radsport",
         "description":"Kampf um Gesamtführung intensiviert sich. "
                      "Teamtaktiken prägen das Rennen. "
                      "Zuschauer feiern packende Duelle. "
                      "Nächste Etappen versprechen weitere Spannung. "
                      "Fahrer planen gezielte Form.",
         "importance":3, "date":"2025-04-22"},
    ],
    "Technologie": [
        {"title":"Neuer KI-Chip angekündigt",
         "link":"https://news.example/tech/ki-chip",
         "description":"Hersteller stellt energieeffizienten KI-Chip vor. "
                      "Leistung pro Watt verbessert sich deutlich. "
                      "Einsatz in Rechenzentren angedacht. "
                      "Kooperationen mit Forschungseinrichtungen laufen. "
                      "Markteinführung für 2026 geplant.",
         "importance":5, "date":"2025-10-30"},
        {"title":"5G-Privatnetze für Industrie wachsen",
         "link":"https://news.example/tech/5g",
         "description":"Unternehmen bauen private 5G-Netze für Fabriken. "
                      "Echtzeitsteuerung und Sensorik profitieren. "
                      "Regulatorische Fragen bleiben offen. "
                      "Pilotprojekte zeigen Potenzial. "
                      "Skalierung ist nächste Herausforderung.",
         "importance":4, "date":"2025-08-20"},
        {"title":"Quantenfehlerkorrektur verbessert Stabilität",
         "link":"https://news.example/tech/quanten",
         "description":"Ergebnisse in Fehlerkorrektur sind vielversprechend. "
                      "Schritte Richtung praktikabler Quantenrechner werden gemacht. "
                      "Forschungspartner erhöhen Kooperation. "
                      "Industrie beobachtet Fortschritte. "
                      "Konkrete Anwendungen sind Zukunftsmusik.",
         "importance":5, "date":"2025-07-09"},
        {"title":"Open-Source-Tools vereinfachen Tests",
         "link":"https://news.example/tech/opensrc",
         "description":"Community-Projekte bringen modulare Testtools. "
                      "Entwickler teilen Workflows und Module. "
                      "CI/CD-Integration wird vereinfacht. "
                      "Unternehmen profitieren von schnellerer Time-to-Market. "
                      "Beiträge aus vielen Ländern unterstützen Wachstum.",
         "importance":3, "date":"2025-06-16"},
        {"title":"Cloudanbieter veröffentlichen Nachhaltigkeits-Tools",
         "link":"https://news.example/tech/cloudgreen",
         "description":"Neue Tools messen und helfen CO2 zu reduzieren. "
                      "Planung für energieeffiziente Workloads wird leichter. "
                      "ESG-Reporting profitiert von standardisierten Daten. "
                      "Kunden können Emissionen besser verfolgen. "
                      "Branche diskutiert weitere Standards.",
         "importance":3, "date":"2025-03-12"},
    ],
    "Weltweit": [
        {"title":"UNO initiiert Klimapartnerschaften",
         "link":"https://news.example/welt/klima",
         "description":"Staaten einigen sich auf Technologieaustausch. "
                      "Finanzierungshilfen für Anpassung geplant. "
                      "Monitoring-Mechanismen sind vorgesehen. "
                      "Entwicklungsländer sollen gezielt unterstützt werden. "
                      "Internationale Organisationen begrüßen Initiative.",
         "importance":5, "date":"2025-10-05"},
        {"title":"Friedensgespräche beginnen",
         "link":"https://news.example/welt/frieden",
         "description":"Vermittler starten Gespräche zur Deeskalation. "
                      "Humanitäre Themen stehen auf der Agenda. "
                      "Gefangenenaustausch wird diskutiert. "
                      "Prozess gilt als fragil, aber notwendig. "
                      "Beobachter bleiben vorsichtig optimistisch.",
         "importance":5, "date":"2025-09-22"},
        {"title":"Weltbank finanziert Infrastrukturprojekte",
         "link":"https://news.example/weltbank/infrastruktur",
         "description":"Kredite für nachhaltige Infrastruktur werden vergeben. "
                      "Projekte zielen auf Wasser, Energie und Verkehr. "
                      "Umweltprüfungen sind Bestandteil der Finanzierung. "
                      "Regierungen versprechen mehr Transparenz. "
                      "Beschäftigungseffekte werden erwartet.",
         "importance":4, "date":"2025-08-11"},
        {"title":"Pandemieprävention: Impfstofflager ausgebaut",
         "link":"https://news.example/welt/impfstoffe",
         "description":"Strategische Lager für Impfstoffe werden aufgebaut. "
                      "Schnelle Verfügbarkeit bei Ausbrüchen ist Ziel. "
                      "Logistiknetzwerke werden optimiert. "
                      "Multilaterale Finanzierung unterstützt Maßnahmen. "
                      "Regionale Kooperationen sind geplant.",
         "importance":4, "date":"2025-06-05"},
        {"title":"Kultureller Austausch stärkt Dialog",
         "link":"https://news.example/welt/kultur",
         "description":"Internationales Festival fördert Dialog und Austausch. "
                      "Künstler aus vielen Ländern beteiligen sich. "
                      "Workshops und Ausstellungen stehen im Fokus. "
                      "Veranstaltung zieht zahlreiche Besucher an. "
                      "Netzwerke für Kooperation werden geknüpft.",
         "importance":2, "date":"2025-03-08"},
    ],
    "Allgemein": [
        {"title":"Deutsche Bahn meldet Verbesserungen",
         "link":"https://news.example/allgemein/bahn",
         "description":"Die Pünktlichkeit hat sich verbessert. "
                      "Instandhaltungspläne und neue Abläufe helfen. "
                      "Kunden fordern dennoch mehr Transparenz. "
                      "Ausbauprojekte sind langfristig geplant. "
                      "Reisequalität soll weiter steigen.",
         "importance":3, "date":"2025-10-01"},
        {"title":"Stadtplanung fördert Grünflächen",
         "link":"https://news.example/allgemein/gruen",
         "description":"Kommunen beginnen neue Begrünungsprojekte. "
                      "Mikroklima und Naherholung profitieren. "
                      "Bürger werden stärker eingebunden. "
                      "Fördermittel unterstützen Umsetzung. "
                      "Lebensqualität soll steigen.",
         "importance":2, "date":"2025-06-05"},
        {"title":"Verbraucherschutz bei Online-Käufen gestärkt",
         "link":"https://news.example/allgemein/verbraucher",
         "description":"Neue Regeln verbessern Informationspflichten von Händlern. "
                      "Rückgaberechte wurden präzisiert. "
                      "Transparenz bei Preisen ist Pflicht. "
                      "Kontrollen für Verstöße werden intensiviert. "
                      "Verbraucher profitieren langfristig.",
         "importance":4, "date":"2025-08-01"},
        {"title":"Bibliotheken öffnen mit digitalen Angeboten",
         "link":"https://news.example/allgemein/bibliotheken",
         "description":"Städtische Bibliotheken erweitern digitale Angebote. "
                      "Lernräume und Workshops sind Teil des Angebots. "
                      "Kooperationen mit Schulen werden intensiviert. "
                      "Flexiblere Öffnungszeiten dienen Nutzern. "
                      "Bildungsgerechtigkeit soll gefördert werden.",
         "importance":2, "date":"2025-02-01"},
        {"title":"Katastrophenschutz übt Evakuierungen",
         "link":"https://news.example/allgemein/katastrophen",
         "description":"Übungen bereiten Behörden auf Flut- und Sturmszenarien vor. "
                      "Rettungskräfte und Verwaltung koordinierten Maßnahmen. "
                      "Kommunikation und Evakuierungsrouten wurden getestet. "
                      "Erkenntnisse verbessern künftige Reaktionspläne. "
                      "Freiwillige beteiligten sich umfassend.",
         "importance":3, "date":"2025-01-08"},
    ]
}

# -----------------------
# Analyzer: einfache, lokale "KI" (Statistiken, Schlüsselwörter, Sentiment-Proxy)
# -----------------------
POS_WORDS = {"gut","stark","erfolgreich","sorgt","verbessert","gewinnt","stärkt","begrüßt","optimistisch"}
NEG_WORDS = {"kritisch","warnen","problem","stört","fragil","Krise".lower(), "streit", "risiko"}

def analyze_news_summary(category=None):
    """
    Liefert:
    - Top-Schlagwörter (häufige Wörter aus Titeln und Beschreibungen)
    - Einfacher Sentiment-Score (häufigkeit positiver vs. negativer Stichwörter)
    - Durchschnittliche Wichtigkeit der angezeigten Artikel
    """
    items = []
    if category and category in NEWS:
        items = NEWS[category]
    else:
        for v in NEWS.values():
            items += v

    text = " ".join([it["title"] + " " + it["description"] for it in items]).lower()
    # Tokenisierung sehr einfach: split on non-letter
    tokens = [w.strip(".,:;!?()[]\"'") for w in text.split() if len(w.strip(".,:;!?()[]\"'"))>2]
    counter = Counter(tokens)
    common = [k for k,_ in counter.most_common(10) if k.isalpha()][:8]

    # Sentiment proxy
    pos = sum(counter[w] for w in POS_WORDS if w in counter)
    neg = sum(counter[w] for w in NEG_WORDS if w in counter)
    sentiment = "neutral"
    if pos > neg:
        sentiment = "positiv"
    elif neg > pos:
        sentiment = "negativ"

    avg_importance = round(sum(it.get("importance",1) for it in items)/max(1,len(items)),2)

    return {
        "top_keywords": common,
        "sentiment": sentiment,
        "avg_importance": avg_importance,
        "item_count": len(items)
    }

# -----------------------
# GUI: Tkinter App
# -----------------------
class LuminaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        ensure_files_exist()
        self.users = load_json(USERS_FILE)
        self.settings = load_json(SETTINGS_FILE)
        # defaults if missing
        if "theme" not in self.settings: self.settings["theme"] = "Hell"
        if "sort_mode" not in self.settings: self.settings["sort_mode"] = "neueste"

        self.title("Lumina News – Offline")
        self.geometry("1000x650")
        self.minsize(900,600)

        # state
        self.current_user = None
        self.current_category = None

        # theme colors
        self.THEMES = {
            "Hell": {"bg":"#f5f7fa","fg":"#111827","panel":"#ffffff","accent":"#2563eb","muted":"#6b7280"},
            "Dunkel":{"bg":"#0b1020","fg":"#e6eef8","panel":"#0f1724","accent":"#60a5fa","muted":"#9ca3af"},
            "Neon":{"bg":"#040714","fg":"#e6fffa","panel":"#061022","accent":"#00ffe1","muted":"#9be7d6"}
        }

        self.style = ttk.Style(self)
        self.apply_theme(self.settings["theme"])

        # layout frames
        self.container = ttk.Frame(self)
        self.container.pack(fill="both", expand=True)
        # create frames
        self.login_frame = LoginFrame(self.container, self)
        self.main_frame = MainFrame(self.container, self)
        self.login_frame.grid(row=0, column=0, sticky="nsew")
        self.main_frame.grid(row=0, column=0, sticky="nsew")

        self.show_login()

    def apply_theme(self, theme_name):
        theme = self.THEMES.get(theme_name, self.THEMES["Hell"])
        self.configure(bg=theme["bg"])
        self.style.configure("TFrame", background=theme["bg"])
        self.style.configure("TLabel", background=theme["bg"], foreground=theme["fg"])
        self.style.configure("Header.TLabel", font=("Helvetica",16,"bold"), background=theme["bg"], foreground=theme["accent"])
        self.style.configure("Card.TFrame", background=theme["panel"])
        self.style.configure("Muted.TLabel", background=theme["bg"], foreground=theme["muted"])
        self.settings["theme"] = theme_name
        save_json(SETTINGS_FILE, self.settings)

    def show_login(self):
        self.login_frame.tkraise()

    def show_main(self, user):
        self.current_user = user
        self.main_frame.refresh_on_show()
        self.main_frame.tkraise()

    def logout(self):
        self.current_user = None
        self.show_login()

    def update_settings(self, theme=None, sort_mode=None):
        if theme:
            self.apply_theme(theme)
        if sort_mode:
            self.settings["sort_mode"] = sort_mode
        save_json(SETTINGS_FILE, self.settings)
        # refresh UI
        self.main_frame.refresh_on_theme_change()

# -----------------------
# Login Frame
# -----------------------
class LoginFrame(ttk.Frame):
    def __init__(self, parent, app: LuminaApp):
        super().__init__(parent)
        self.app = app
        self.build_ui()

    def build_ui(self):
        pad = {"padx":10,"pady":6}
        header = ttk.Label(self, text="Lumina News", style="Header.TLabel")
        header.pack(pady=(40,10))

        sub = ttk.Label(self, text="Offline News-Reader — Login oder Registrierung", style="Muted.TLabel")
        sub.pack()

        frm = ttk.Frame(self, padding=12)
        frm.pack(pady=20)

        ttk.Label(frm, text="Benutzername:").grid(row=0,column=0,sticky="e", **pad)
        self.user_entry = ttk.Entry(frm, width=30)
        self.user_entry.grid(row=0,column=1, **pad)

        ttk.Label(frm, text="Passwort:").grid(row=1,column=0,sticky="e", **pad)
        self.pass_entry = ttk.Entry(frm, width=30, show="*")
        self.pass_entry.grid(row=1,column=1, **pad)

        btn_frame = ttk.Frame(self)
        btn_frame.pack()
        ttk.Button(btn_frame, text="Login", command=self.login).grid(row=0,column=0,padx=6)
        ttk.Button(btn_frame, text="Registrieren", command=self.register).grid(row=0,column=1,padx=6)
        ttk.Button(btn_frame, text="Gast", command=self.guest).grid(row=0,column=2,padx=6)

    def login(self):
        u = self.user_entry.get().strip()
        p = self.pass_entry.get().strip()
        if not u or not p:
            messagebox.showwarning("Fehler","Bitte alle Felder ausfüllen.")
            return
        users = load_json(USERS_FILE)
        user = users.get(u)
        if user and user.get("password_hash") == hash_password(p):
            messagebox.showinfo("Erfolg",f"Willkommen, {u}!")
            self.app.show_main(u)
            self.user_entry.delete(0,tk.END); self.pass_entry.delete(0,tk.END)
        else:
            messagebox.showerror("Fehler","Ungültige Anmeldedaten.")

    def register(self):
        u = self.user_entry.get().strip()
        p = self.pass_entry.get().strip()
        if not u or not p:
            messagebox.showwarning("Fehler","Bitte alle Felder ausfüllen.")
            return
        users = load_json(USERS_FILE)
        if u in users:
            messagebox.showerror("Fehler","Benutzername existiert bereits.")
            return
        users[u] = {"password_hash": hash_password(p), "created": datetime.utcnow().isoformat()}
        save_json(USERS_FILE, users)
        messagebox.showinfo("Erfolg","Registrierung abgeschlossen. Du kannst dich nun einloggen.")
        self.user_entry.delete(0,tk.END); self.pass_entry.delete(0,tk.END)

    def guest(self):
        self.app.show_main("Gast")

# -----------------------
# Main Frame (Haupt-UI)
# -----------------------
class MainFrame(ttk.Frame):
    def __init__(self, parent, app: LuminaApp):
        super().__init__(parent)
        self.app = app
        self.current_list = []
        self.build_ui()

    def build_ui(self):
        # Top bar
        top = ttk.Frame(self, padding=8)
        top.pack(fill="x")
        self.title_lbl = ttk.Label(top, text="Lumina News", style="Header.TLabel")
        self.title_lbl.pack(side="left")
        self.user_lbl = ttk.Label(top, text="", style="Muted.TLabel")
        self.user_lbl.pack(side="right")

        # Body panels: left categories, mid list, right detail
        body = ttk.Frame(self)
        body.pack(fill="both", expand=True, padx=10, pady=8)

        # Categories
        self.cat_panel = ttk.Frame(body, width=200, style="Card.TFrame", padding=8)
        self.cat_panel.pack(side="left", fill="y", padx=(0,10))
        ttk.Label(self.cat_panel, text="Kategorien", style="Header.TLabel").pack(pady=(4,8))
        self.cat_listbox = tk.Listbox(self.cat_panel, height=12, bd=0, highlightthickness=0, activestyle="none")
        self.cat_listbox.pack(fill="both", expand=True)
        for c in NEWS.keys():
            self.cat_listbox.insert(tk.END, c)
        self.cat_listbox.bind("<<ListboxSelect>>", lambda e: self.on_category_select())

        # Middle: news list
        center = ttk.Frame(body)
        center.pack(side="left", fill="both", expand=True)

        ctrl = ttk.Frame(center)
        ctrl.pack(fill="x", pady=(0,6))
        ttk.Label(ctrl, text="Suche:", style="Muted.TLabel").pack(side="left", padx=(6,4))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(ctrl, textvariable=self.search_var)
        search_entry.pack(side="left", fill="x", expand=True, padx=(0,6))
        search_entry.bind("<Return>", lambda e: self.refresh_news_list())

        ttk.Label(ctrl, text="Sortierung:", style="Muted.TLabel").pack(side="left", padx=(6,4))
        self.sort_combo = ttk.Combobox(ctrl, values=["neueste","wichtig"], width=10, state="readonly")
        self.sort_combo.set(self.app.settings.get("sort_mode","neueste"))
        self.sort_combo.pack(side="left", padx=(0,6))
        self.sort_combo.bind("<<ComboboxSelected>>", lambda e: self.on_sort_change())

        # scrollable list area
        self.news_canvas = tk.Canvas(center, bd=0, highlightthickness=0)
        self.news_scroll = ttk.Scrollbar(center, orient="vertical", command=self.news_canvas.yview)
        self.news_inner = ttk.Frame(self.news_canvas)
        self.news_canvas.configure(yscrollcommand=self.news_scroll.set)
        self.news_canvas.create_window((0,0), window=self.news_inner, anchor="nw")
        self.news_inner.bind("<Configure>", lambda e: self.news_canvas.configure(scrollregion=self.news_canvas.bbox("all")))
        self.news_canvas.pack(side="left", fill="both", expand=True)
        self.news_scroll.pack(side="right", fill="y")

        # Right: detail & analyzer
        right = ttk.Frame(body, width=320, style="Card.TFrame", padding=8)
        right.pack(side="right", fill="y", padx=(10,0))
        ttk.Label(right, text="Vorschau", style="Header.TLabel").pack(pady=(6,8))
        self.detail_title = ttk.Label(right, text="", wraplength=300, font=("Helvetica",12,"bold"))
        self.detail_title.pack(anchor="w")
        self.detail_meta = ttk.Label(right, text="", style="Muted.TLabel")
        self.detail_meta.pack(anchor="w", pady=(2,8))
        self.detail_text = ScrolledText(right, height=14, wrap="word")
        self.detail_text.pack(fill="both", expand=True)
        self.detail_text.config(state="disabled")
        ttk.Button(right, text="Artikel im Browser öffnen", command=self.open_link).pack(pady=(6,4), fill="x")
        ttk.Separator(right, orient="horizontal").pack(fill="x", pady=8)
        ttk.Label(right, text="Analyzer", style="Header.TLabel").pack(pady=(4,6))
        self.analyzer_txt = ttk.Label(right, text="", wraplength=300)
        self.analyzer_txt.pack()
        ttk.Button(right, text="Analyse (Kategorie)", command=self.run_analyze_category).pack(pady=6, fill="x")
        ttk.Button(right, text="Analyse (Gesamt)", command=self.run_analyze_global).pack(pady=(0,6), fill="x")

        # bottom controls
        bottom = ttk.Frame(self, padding=8)
        bottom.pack(fill="x")
        ttk.Button(bottom, text="Einstellungen", command=self.open_settings).pack(side="left")
        ttk.Button(bottom, text="Abmelden", command=self.app.logout).pack(side="right")

    def refresh_on_show(self):
        # called when frame shown
        self.user_lbl.config(text=f"Angemeldet als: {self.app.current_user}")
        # select first category if none
        if self.app.current_category is None:
            self.cat_listbox.selection_clear(0, tk.END)
            self.cat_listbox.selection_set(0)
            self.on_category_select()
        else:
            # select current category
            keys = list(NEWS.keys())
            try:
                idx = keys.index(self.app.current_category)
                self.cat_listbox.selection_clear(0, tk.END)
                self.cat_listbox.selection_set(idx)
            except ValueError:
                pass
            self.on_category_select()

        # analyzer initial
        self.analyzer_txt.config(text="Analyzer bereit.")

    def refresh_on_theme_change(self):
        # apply theme updates visually if needed
        self.app.apply_theme(self.app.settings.get("theme","Hell"))

    def on_category_select(self):
        sel = self.cat_listbox.curselection()
        if not sel: return
        idx = sel[0]
        cat = self.cat_listbox.get(idx)
        self.app.current_category = cat
        self.refresh_news_list()

    def on_sort_change(self):
        mode = self.sort_combo.get()
        self.app.update_settings(sort_mode=mode)
        self.refresh_news_list()

    def refresh_news_list(self):
        # clear list
        for w in self.news_inner.winfo_children():
            w.destroy()
        q = self.search_var.get().strip().lower()
        cat = self.app.current_category or list(NEWS.keys())[0]
        items = NEWS.get(cat, []).copy()
        # filter
        if q:
            items = [it for it in items if q in it["title"].lower() or q in it["description"].lower()]
        # sort
        mode = self.app.settings.get("sort_mode","neueste")
        if mode == "wichtig":
            items.sort(key=lambda x: x.get("importance",0), reverse=True)
        else:
            items.sort(key=lambda x: x.get("date",""), reverse=True)
        self.current_list = items

        for it in items:
            card = ttk.Frame(self.news_inner, style="Card.TFrame", padding=8)
            card.pack(fill="x", padx=6, pady=6)
            lbl_title = ttk.Label(card, text=it["title"], font=("Helvetica",11,"bold"), wraplength=560)
            lbl_title.pack(anchor="w")
            lbl_meta = ttk.Label(card, text=f"{it['date']}  |  Wichtigkeit: {it['importance']}", style="Muted.TLabel")
            lbl_meta.pack(anchor="w", pady=(2,4))
            excerpt = it["description"].split(".")[0] + "."
            lbl_excerpt = ttk.Label(card, text=excerpt, wraplength=560)
            lbl_excerpt.pack(anchor="w")
            btn = ttk.Button(card, text="Vorschau", command=lambda i=it: self.show_detail(i))
            btn.pack(anchor="e", pady=(6,0))

        # show first detail automatically
        if self.current_list:
            self.show_detail(self.current_list[0])
        else:
            self.clear_detail()

    def show_detail(self, item):
        self.detail_title.config(text=item["title"])
        self.detail_meta.config(text=f"Datum: {item['date']}  | Wichtigkeit: {item['importance']}\nLink: {item['link']}")
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert(tk.END, item["description"])
        self.detail_text.config(state="disabled")
        self.selected_item = item

    def clear_detail(self):
        self.detail_title.config(text="")
        self.detail_meta.config(text="")
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.config(state="disabled")
        self.selected_item = None

    def open_link(self):
        if not hasattr(self, "selected_item") or not self.selected_item:
            messagebox.showinfo("Info","Keine Nachricht ausgewählt.")
            return
        url = self.selected_item.get("link")
        if url:
            webbrowser.open(url)

    def run_analyze_category(self):
        cat = self.app.current_category or list(NEWS.keys())[0]
        res = analyze_news_summary(cat)
        txt = (f"Analyse für {cat}:\n"
               f"- Top Keywords: {', '.join(res['top_keywords']) or 'keine'}\n"
               f"- Stimmung (Proxy): {res['sentiment']}\n"
               f"- Durchschnittliche Wichtigkeit: {res['avg_importance']}\n"
               f"- Artikelanzahl: {res['item_count']}")
        self.analyzer_txt.config(text=txt)

    def run_analyze_global(self):
        res = analyze_news_summary(None)
        txt = (f"Globale Analyse:\n"
               f"- Top Keywords: {', '.join(res['top_keywords']) or 'keine'}\n"
               f"- Stimmung (Proxy): {res['sentiment']}\n"
               f"- Durchschnittliche Wichtigkeit: {res['avg_importance']}\n"
               f"- Artikelanzahl: {res['item_count']}")
        self.analyzer_txt.config(text=txt)

    def open_settings(self):
        dlg = SettingsDialog(self, self.app)
        self.wait_window(dlg)
        # after dialog: apply theme/sort
        self.app.update_settings(theme=self.app.settings.get("theme"), sort_mode=self.app.settings.get("sort_mode"))
        self.sort_combo.set(self.app.settings.get("sort_mode","neueste"))
        self.refresh_news_list()

# -----------------------
# Settings Dialog
# -----------------------
class SettingsDialog(tk.Toplevel):
    def __init__(self, parent: MainFrame, app: LuminaApp):
        super().__init__(parent)
        self.app = app
        self.title("Einstellungen")
        self.geometry("360x220")
        self.transient(parent)
        self.build_ui()

    def build_ui(self):
        pad = {"padx":8,"pady":6}
        ttk.Label(self, text="Designmodus:").pack(anchor="w", **pad)
        self.theme_var = tk.StringVar(value=self.app.settings.get("theme","Hell"))
        ttk.Combobox(self, values=list(self.app.THEMES.keys()), textvariable=self.theme_var, state="readonly").pack(fill="x", **pad)

        ttk.Label(self, text="Sortierung:").pack(anchor="w", **pad)
        self.sort_var = tk.StringVar(value=self.app.settings.get("sort_mode","neueste"))
        ttk.Combobox(self, values=["neueste","wichtig"], textvariable=self.sort_var, state="readonly").pack(fill="x", **pad)

        ttk.Button(self, text="Speichern", command=self.on_save).pack(pady=12)

    def on_save(self):
        theme = self.theme_var.get()
        sort_mode = self.sort_var.get()
        self.app.settings["theme"] = theme
        self.app.settings["sort_mode"] = sort_mode
        save_json(SETTINGS_FILE, self.app.settings)
        self.app.apply_theme(theme)
        self.destroy()

# -----------------------
# Start App
# -----------------------
def main():
    app = LuminaApp()
    app.mainloop()

if __name__ == "__main__":
    main()
