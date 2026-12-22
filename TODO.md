# TODO — TemplatePlugin

---

## Quick start — run the generator script

```bash
python create_plugin.py
```

The script asks for the plugin name, type (Extensions / SystemPlugins), description and author, then copies the
template, renames all files and folders, and replaces every placeholder automatically.
After it finishes, only the manual steps below remain.

---

## English

### 1. Setup screen
Adjust `src/YourPlugin/setup.xml` to your config entries.
The `Setup.__init__` call in `plugin.py` references it:
```python
Setup.__init__(self, session, "YourPlugin", "Extensions/YourPlugin", PluginLanguageDomain)
```

### 2. Plugin descriptor
In `Plugins()` adjust:
- `name` — displayed in the plugin menu
- `description` — short description shown below the name
- `icon` — path to your `plugin.png`
- `where` — `WHERE_PLUGINMENU`, `WHERE_EXTENSIONSMENU`, `WHERE_SESSIONSTART`, etc.

### 3. Config
Add or remove config entries in `plugin.py` under `config.plugins.YourPlugin`.

### 4. GitHub Actions
- Enable Actions in the new repository under **Settings → Actions → Allow all actions**
- Check `.github/workflows/` — adjust build targets, package names and any secrets if needed
- Required secrets (if used): check `buildbot.yml` and `autotag.yml`

### 5. SonarCloud
The "Code quality" badges in `README.md` need a project on [sonarcloud.io](https://sonarcloud.io) with the key
`oe-alliance-plugins_YourPlugin`. Without one remove that row of the table and the SonarQube logo below it.

### 6. Overview and credits
Add the key features to the overview in `README.md`, there is an example in a comment.
Check the credits in `README.md`. If the plugin is based on the work of others, name them there.

---

## Deutsch

### 1. Setup-Screen
`src/DeinPlugin/setup.xml` an die gewünschten Config-Einträge anpassen.
Der `Setup.__init__`-Aufruf in `plugin.py` referenziert diese Datei:
```python
Setup.__init__(self, session, "DeinPlugin", "Extensions/DeinPlugin", PluginLanguageDomain)
```

### 2. Plugin-Descriptor
In `Plugins()` anpassen:
- `name` — wird im Plugin-Menü angezeigt
- `description` — Kurzbeschreibung unterhalb des Namens
- `icon` — Pfad zur `plugin.png`
- `where` — `WHERE_PLUGINMENU`, `WHERE_EXTENSIONSMENU`, `WHERE_SESSIONSTART` usw.

### 3. Config
Config-Einträge in `plugin.py` unter `config.plugins.DeinPlugin` hinzufügen oder entfernen.

### 4. GitHub Actions
- Actions im neuen Repository aktivieren: **Settings → Actions → Allow all actions**
- `.github/workflows/` prüfen — Build-Ziele, Paketnamen und Secrets bei Bedarf anpassen
- Benötigte Secrets (falls verwendet): in `buildbot.yml` und `autotag.yml` nachsehen

### 5. SonarCloud
Die Badges in der Zeile "Code quality" der `README.md` brauchen ein Projekt auf [sonarcloud.io](https://sonarcloud.io)
mit dem Schlüssel `oe-alliance-plugins_DeinPlugin`. Ohne Projekt diese Tabellenzeile und das SonarQube-Logo darunter entfernen.

### 6. Overview und Credits
Im Overview der `README.md` die wichtigsten Funktionen ergänzen, ein Beispiel steht dort als Kommentar.
Die Credits in der `README.md` prüfen. Baut das Plugin auf der Arbeit anderer auf, diese dort nennen.
