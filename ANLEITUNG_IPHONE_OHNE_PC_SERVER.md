# PraktikumsFinder LU/ZG – iPhone-PWA ohne eigenen PC-Server

Diese Version läuft als **Cloud-PWA**. Nach dem Hochladen auf GitHub Pages kannst du sie von überall auf deinem iPhone öffnen. Dein Windows-PC muss danach nicht laufen.

## Was du brauchst

- Einen GitHub-Account
- Einen Windows-PC für das erstmalige Hochladen
- Dein iPhone mit Safari
- Internetverbindung

## Wichtige Erklärung

Eine PWA kann auf dem iPhone wie eine App zum Home-Bildschirm hinzugefügt werden. Damit sie von überall funktioniert, muss sie über eine HTTPS-Adresse erreichbar sein, z. B. über GitHub Pages. Die automatische Suche läuft hier über **GitHub Actions** und nicht über deinen PC.

---

# Teil A – GitHub-Repository erstellen

1. Öffne am Windows-PC: `https://github.com`
2. Melde dich an oder erstelle ein Konto.
3. Klicke oben rechts auf **+**.
4. Wähle **New repository**.
5. Repository-Name eingeben, zum Beispiel:

```text
praktikumsfinder-luzg
```

6. Wähle **Public**.
7. Klicke auf **Create repository**.

---

# Teil B – Dateien hochladen

1. Entpacke die ZIP-Datei vollständig.
2. Öffne den entpackten Ordner.
3. Markiere **alle Dateien und Ordner** im Ordner, also unter anderem:

```text
index.html
app.js
styles.css
manifest.webmanifest
service-worker.js
app-data.js
data/
assets/
scripts/
.github/
```

4. Ziehe diese Dateien in dein neues GitHub-Repository in den Browser.
5. Klicke unten auf **Commit changes**.

Wichtig: Lade nicht den übergeordneten ZIP-Ordner hoch, sondern den Inhalt daraus.

---

# Teil C – GitHub Pages aktivieren

1. Im Repository oben auf **Settings** klicken.
2. Links auf **Pages** klicken.
3. Bei **Build and deployment** auswählen:
   - Source: **Deploy from a branch**
   - Branch: **main**
   - Folder: **/ (root)**
4. Auf **Save** klicken.
5. Warte 1–3 Minuten.
6. GitHub zeigt dir eine Adresse, ungefähr so:

```text
https://dein-name.github.io/praktikumsfinder-luzg/
```

Diese Adresse ist deine App-Adresse.

---

# Teil D – Automatische Aktualisierung aktivieren

1. Im Repository auf **Settings** klicken.
2. Links auf **Actions** → **General** klicken.
3. Bei **Workflow permissions** auswählen:
   - **Read and write permissions**
4. Speichern.
5. Oben im Repository auf **Actions** klicken.
6. Workflow **Praktikumsstellen aktualisieren** öffnen.
7. Auf **Run workflow** klicken.

Danach aktualisiert GitHub die Datei `data/jobs.json` automatisch ungefähr alle 30 Minuten. GitHub kann geplante Workflows manchmal verzögern. Das ist normal.

---

# Teil E – Auf dem iPhone installieren

1. Öffne auf dem iPhone **Safari**.
2. Gib deine GitHub-Pages-Adresse ein, zum Beispiel:

```text
https://dein-name.github.io/praktikumsfinder-luzg/
```

3. Warte, bis die App geladen ist.
4. Tippe unten auf das **Teilen-Symbol**.
5. Wähle **Zum Home-Bildschirm**.
6. Tippe auf **Hinzufügen**.

Jetzt ist die App als Icon auf deinem iPhone installiert.

---

# Bedienung

Unten gibt es vier Bereiche:

- **Stellen**: Liste, Suche, Filter, Sortierung
- **Karte**: Alle aktuell gefilterten Stellen auf einer stabilen internen Karte
- **Merkliste**: Gespeicherte Stellen, Status und Notizen
- **Info**: Hinweise zur App

In der Kartenansicht kannst du auf einen Marker klicken. Danach erscheinen die Kerndaten zur Stelle.

---

# Fehlerbehebung

## Die App zeigt nur eine weisse Seite

- Prüfe, ob `index.html`, `app.js`, `styles.css` und `app-data.js` wirklich im Hauptordner des Repositorys liegen.
- Prüfe, ob GitHub Pages auf `/ (root)` eingestellt ist.

## Die Karte zeigt keine Marker

- Prüfe, ob `data/jobs.json` hochgeladen wurde.
- Öffne die App und tippe auf **Daten neu laden**.
- Setze die Filter zurück.

## Die App wird nicht zum Home-Bildschirm hinzugefügt

- Öffne die App unbedingt in **Safari**.
- Nicht in Chrome oder innerhalb der GitHub-App öffnen.

## Automatische Aktualisierung läuft nicht

- Prüfe unter **Settings → Actions → General**, ob **Read and write permissions** aktiviert ist.
- Öffne **Actions** und starte den Workflow einmal manuell.

---

# Sicherheit

- Die App benötigt keine Standortberechtigung.
- Die App speichert Merkliste, Notizen und Bewerbungsstatus nur lokal auf deinem iPhone.
- Es gibt keinen eigenen privaten Server und keinen Zugangscode mehr.
- Externe Originalinserate öffnen sich in Safari.
