import tkinter as tk
from tkinter import ttk, messagebox
import json
import datetime
import random

# ==============================================
# 📰 LUMINA NEWS - OFFLINE GUI EDITION
# ==============================================

APP_TITLE = "Lumina News"
APP_VERSION = "1.2.0"

# In-Memory "Database"
users = {}
settings = {"theme": "light", "sort_mode": "newest"}

# News-Daten (Kurzfassungen + echte Themen)
news_data = {
    "Powi": [
        {
            "title": "Schulen starten Nachhaltigkeitsprojekte",
            "desc": "Immer mehr Schulen beteiligen sich an Programmen für nachhaltige Bildung. "
                    "Ziel ist, Schüler stärker für Umweltthemen zu sensibilisieren. "
                    "Lehrer werden geschult, Nachhaltigkeit in den Unterricht zu integrieren. "
                    "Die Projekte werden vom Bund gefördert. "
                    "Bis 2026 sollen über 300 Schulen teilnehmen.",
            "link": "https://www.bundesregierung.de",
            "date": "2025-10-30",
            "importance": 4
        },
        {
            "title": "Digitalpakt Schule zeigt erste Ergebnisse",
            "desc": "Der Digitalpakt Schule trägt Früchte. "
                    "Viele Schulen berichten über deutlich bessere Ausstattung. "
                    "Lernplattformen und Tablets gehören nun zum Alltag. "
                    "Lehrer sehen Fortschritte, aber auch neue Herausforderungen. "
                    "Weitere Fördermittel sind geplant.",
            "link": "https://www.kmk.org",
            "date": "2025-10-28",
            "importance": 3
        },
    ],
    "Wirtschaft": [
        {
            "title": "Inflation sinkt auf 2,1 Prozent",
            "desc": "Die Inflation in Deutschland ist weiter rückläufig. "
                    "Gründe sind sinkende Energiepreise und stabile Löhne. "
                    "Verbraucher spüren leichte Entlastung im Alltag. "
                    "Experten sehen eine stabile Entwicklung. "
                    "Die EZB hält an ihrem vorsichtigen Kurs fest.",
            "link": "https://www.destatis.de",
            "date": "2025-10-31",
            "importance": 5
        },
    ],
    "Politik": [
        {
            "title": "Bundestag beschließt Klimagesetz",
            "desc": "Nach langen Debatten hat der Bundestag ein neues Klimagesetz verabschiedet. "
                    "Das Gesetz legt strengere Ziele für CO₂-Reduktion fest. "
                    "Es wurde mit breiter Mehrheit angenommen. "
                    "Umweltschützer begrüßen den Schritt. "
                    "Die Opposition fordert aber konkretere Maßnahmen.",
            "link": "https://www.tagesschau.de",
            "date": "2025-11-01",
            "importance": 5
        },
    ],
    "Sport": [
        {
            "title": "Bayern München gewinnt Bundesliga-Titel",
            "desc": "Der FC Bayern hat erneut den Meistertitel gewonnen. "
                    "Es ist der 12. Titel in Folge. "
                    "Trainer und Mannschaft zeigten eine starke Saisonleistung. "
                    "Fans feiern den Triumph ausgelassen. "
                    "Dortmund landete knapp auf Platz zwei.",
            "link": "https://www.kicker.de",
            "date": "2025-05-18",
            "importance": 5
        },
    ],
    "Technologie": [
        {
            "title": "Neuer KI-Assistent aus Europa vorgestellt",
            "desc": "Ein europäisches Startup hat einen neuen Sprachassistenten vorgestellt. "
                    "Er soll eine datenschutzfreundliche Alternative zu US-Produkten bieten. "
                    "Der Assistent nutzt lokale Verarbeitung statt Cloud. "
                    "Experten loben die Innovation. "
                    "Marktstart ist Anfang 2026 geplant.",
            "link": "https://heise.de",
            "date": "2025-10-29",
            "importance": 4
        },
    ],
    "Weltweit": [
        {
            "title": "UNO startet Friedensinitiative im Nahen Osten",
            "desc": "Die Vereinten Nationen haben eine neue Friedensinitiative gestartet. "
                    "Ziel ist es, Dialog zwischen Konfliktparteien zu fördern. "
                    "Mehrere Länder unterstützen den Plan. "
                    "Diplomaten sprechen von vorsichtigem Optimismus. "
                    "Die Umsetzung soll noch dieses Jahr beginnen.",
            "link": "https://www.un.org",
            "date": "2025-10-20",
            "importance": 5
        },
    ],
    "Allgemein": [
        {
            "title": "Bahn modernisiert Streckennetz",
            "desc": "Die Deutsche Bahn investiert weiter in ihr Schienennetz. "
                    "Bis 2030 sollen über 40 Milliarden Euro in Modernisierung fließen. "
                    "Ziel ist mehr Pünktlichkeit und Effizienz. "
                    "Kunden sollen langfristig profitieren. "
                    "Neue Züge sind ebenfalls geplant.",
            "link": "https://www.deutschebahn.com",
            "date": "2025-10-25",
            "importance": 4
        },
    ]
}

# ==============================================
# Funktionen
# ==============================================

def analyze_trends():
    """Einfache KI-ähnliche Analyse: zeigt häufige Themen in allen News."""
    words = []
    for cat in news_data.values():
        for n in cat:
            words += n["desc"].lower().split()
    keywords = ["klima", "schule", "wirtschaft", "krieg", "digital", "technologie", "umwelt"]
    found = [w for w in keywords if w in words]
    if found:
        return "🧠 Trendanalyse: Häufige Themen → " + ", ".join(found)
    else:
        return "🧠 Trendanalyse: Keine klaren Trends erkannt."


# ==============================================
# GUI Klassen
# ==============================================

class LuminaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1000x600")
        self.resizable(False, False)

        self.current_user = None
        self.style = ttk.Style(self)
        self.configure_theme()
        self.show_login()

    # ---------- Theme Handling ----------
    def configure_theme(self):
        theme = settings.get("theme", "light")
        if theme == "dark":
            bg, fg = "#222", "#eee"
            accent = "#4a90e2"
        elif theme == "neon":
            bg, fg = "#080018", "#39ff14"
            accent = "#ff0090"
        else:
            bg, fg = "#fafafa", "#111"
            accent = "#0078d7"

        self.bg_color, self.fg_color, self.accent_color = bg, fg, accent
        self.style.configure("TLabel", background=bg, foreground=fg, font=("Segoe UI", 11))
        self.style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        self.configure(bg=bg)

    # ---------- Login ----------
    def show_login(self):
        for widget in self.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(frame, text="🌐 Lumina News Login", font=("Segoe UI", 18, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        ttk.Label(frame, text="Benutzername:").grid(row=1, column=0, sticky="e")
        user_entry = ttk.Entry(frame)
        user_entry.grid(row=1, column=1)
        ttk.Label(frame, text="Passwort:").grid(row=2, column=0, sticky="e")
        pass_entry = ttk.Entry(frame, show="*")
        pass_entry.grid(row=2, column=1)

        def login_action():
            u, p = user_entry.get(), pass_entry.get()
            if u in users and users[u] == p:
                self.current_user = u
                self.show_main()
            else:
                messagebox.showerror("Fehler", "Falsche Login-Daten.")

        def register_action():
            u, p = user_entry.get(), pass_entry.get()
            if not u or not p:
                messagebox.showerror("Fehler", "Bitte alle Felder ausfüllen.")
                return
            if u in users:
                messagebox.showerror("Fehler", "Benutzer existiert bereits.")
                return
            users[u] = p
            messagebox.showinfo("Erfolg", "Registrierung erfolgreich! Jetzt einloggen.")

        ttk.Button(frame, text="Login", command=login_action).grid(row=3, column=0, pady=10)
        ttk.Button(frame, text="Registrieren", command=register_action).grid(row=3, column=1, pady=10)

    # ---------- Hauptansicht ----------
    def show_main(self):
        for widget in self.winfo_children():
            widget.destroy()

        left_frame = tk.Frame(self, bg=self.bg_color)
        left_frame.pack(side="left", fill="y", padx=10, pady=10)

        right_frame = tk.Frame(self, bg=self.bg_color)
        right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        ttk.Label(left_frame, text=f"👤 Eingeloggt als: {self.current_user}").pack(pady=10)
        ttk.Button(left_frame, text="⚙️ Einstellungen", command=self.show_settings).pack(fill="x", pady=5)
        ttk.Button(left_frame, text="📊 Analyzer", command=lambda: messagebox.showinfo("Analyzer", analyze_trends())).pack(fill="x", pady=5)
        ttk.Button(left_frame, text="🚪 Logout", command=self.show_login).pack(fill="x", pady=5)

        ttk.Label(left_frame, text="Kategorien:").pack(pady=10)
        for cat in news_data.keys():
            ttk.Button(left_frame, text=cat, command=lambda c=cat: self.show_category(right_frame, c)).pack(fill="x", pady=3)

    # ---------- Kategorie ----------
    def show_category(self, frame, category):
        for widget in frame.winfo_children():
            widget.destroy()

        ttk.Label(frame, text=f"📰 {category} News", font=("Segoe UI", 16, "bold")).pack(pady=10)
        news_list = sorted(
            news_data[category],
            key=lambda x: x["importance"] if settings["sort_mode"] == "important" else x["date"],
            reverse=True
        )

        canvas = tk.Canvas(frame, bg=self.bg_color, highlightthickness=0)
        scroll_y = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        content = tk.Frame(canvas, bg=self.bg_color)

        for n in news_list:
            box = tk.Frame(content, bg=self.bg_color, bd=1, relief="ridge", padx=10, pady=8)
            tk.Label(box, text=n["title"], font=("Segoe UI", 12, "bold"), bg=self.bg_color, fg=self.accent_color).pack(anchor="w")
            tk.Label(box, text=n["desc"], wraplength=650, justify="left", bg=self.bg_color, fg=self.fg_color).pack(anchor="w")
            tk.Label(box, text=f"🔗 {n['link']}", fg=self.accent_color, bg=self.bg_color, font=("Segoe UI", 9, "underline")).pack(anchor="w")
            tk.Label(box, text=f"📅 {n['date']} | Wichtigkeit: {n['importance']}", bg=self.bg_color, fg=self.fg_color).pack(anchor="w", pady=4)
            box.pack(fill="x", pady=5)

        canvas.create_window(0, 0, anchor="nw", window=content)
        canvas.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"), yscrollcommand=scroll_y.set)
        canvas.pack(fill="both", expand=True, side="left")
        scroll_y.pack(fill="y", side="right")

    # ---------- Einstellungen ----------
    def show_settings(self):
        win = tk.Toplevel(self)
        win.title("Einstellungen")
        win.geometry("300x250")
        win.configure(bg=self.bg_color)

        ttk.Label(win, text="🎨 Designmodus:").pack(pady=5)
        theme_box = ttk.Combobox(win, values=["light", "dark", "neon"])
        theme_box.set(settings["theme"])
        theme_box.pack()

        ttk.Label(win, text="🗂 Sortierung:").pack(pady=5)
        sort_box = ttk.Combobox(win, values=["newest", "important"])
        sort_box.set(settings["sort_mode"])
        sort_box.pack()

        def save_settings():
            settings["theme"] = theme_box.get()
            settings["sort_mode"] = sort_box.get()
            self.configure_theme()
            messagebox.showinfo("OK", "Einstellungen gespeichert.")
            win.destroy()

        ttk.Button(win, text="Speichern", command=save_settings).pack(pady=15)


# ==============================================
# Start
# ==============================================
if __name__ == "__main__":
    app = LuminaApp()
    app.mainloop()
