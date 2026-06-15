# TODO — TemplatePlugin

---

## English

### 1. Rename the plugin
Replace every occurrence of `__PLUGIN_NAME__` with your actual plugin name:
- Folder: `src/__PLUGIN_NAME__/` → `src/YourPlugin/`
- In `plugin.py`: config key, class name, `PLUGIN_NAME` constant
- In `pyproject.toml`: package name and metadata
- In `README.md`: title and description

### 2. Setup screen
Create `src/YourPlugin/setup.xml` with your config entries.
The `Setup.__init__` call in `plugin.py` references it:
```python
Setup.__init__(self, session, "YourPlugin", plugin="Extensions/YourPlugin")
```

### 3. Plugin descriptor
In `Plugins()` adjust:
- `name` — displayed in the plugin menu
- `description` — short description shown below the name
- `icon` — path to your `plugin.png`
- `where` — `WHERE_PLUGINMENU`, `WHERE_EXTENSIONSMENU`, `WHERE_SESSIONSTART`, etc.

### 4. Config
Add or remove config entries in `plugin.py` under `config.plugins.YourPlugin`.

### 5. GitHub Actions
- Enable Actions in the new repository under **Settings → Actions → Allow all actions**
- Check `.github/workflows/` — adjust build targets, package names and any secrets if needed
- Required secrets (if used): check `buildbot.yml` and `autotag.yml`

---

## Deutsch

### 1. Plugin umbenennen
Jeden Vorkommen von `__PLUGIN_NAME__` durch den echten Plugin-Namen ersetzen:
- Ordner: `src/__PLUGIN_NAME__/` → `src/DeinPlugin/`
- In `plugin.py`: Config-Key, Klassenname, `PLUGIN_NAME`-Konstante
- In `pyproject.toml`: Paketname und Metadaten
- In `README.md`: Titel und Beschreibung

### 2. Setup-Screen
`src/DeinPlugin/setup.xml` mit den gewünschten Config-Einträgen anlegen.
Der `Setup.__init__`-Aufruf in `plugin.py` referenziert diese Datei:
```python
Setup.__init__(self, session, "DeinPlugin", plugin="Extensions/DeinPlugin")
```

### 3. Plugin-Descriptor
In `Plugins()` anpassen:
- `name` — wird im Plugin-Menü angezeigt
- `description` — Kurzbeschreibung unterhalb des Namens
- `icon` — Pfad zur `plugin.png`
- `where` — `WHERE_PLUGINMENU`, `WHERE_EXTENSIONSMENU`, `WHERE_SESSIONSTART` usw.

### 4. Config
Config-Einträge in `plugin.py` unter `config.plugins.DeinPlugin` hinzufügen oder entfernen.

### 5. GitHub Actions
- Actions im neuen Repository aktivieren: **Settings → Actions → Allow all actions**
- `.github/workflows/` prüfen — Build-Ziele, Paketnamen und Secrets bei Bedarf anpassen
- Benötigte Secrets (falls verwendet): in `buildbot.yml` und `autotag.yml` nachsehen
