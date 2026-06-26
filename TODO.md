# TODO — TemplatePlugin

---

## Quick start — run the generator script

```bash
python create_plugin.py
```

The script asks for the plugin name and type (Extensions / SystemPlugins), then copies the
template, renames all files and folders, and replaces every placeholder automatically.
After it finishes, only the manual steps below remain.

---

## English

### 1. Setup screen
Create `src/YourPlugin/setup.xml` with your config entries.
The `Setup.__init__` call in `plugin.py` references it:
```python
Setup.__init__(self, session, "YourPlugin", plugin="Extensions/YourPlugin")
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

---

## Deutsch

### 1. Setup-Screen
`src/DeinPlugin/setup.xml` mit den gewünschten Config-Einträgen anlegen.
Der `Setup.__init__`-Aufruf in `plugin.py` referenziert diese Datei:
```python
Setup.__init__(self, session, "DeinPlugin", plugin="Extensions/DeinPlugin")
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
