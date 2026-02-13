# 🎵 Setup VS Code Pro pour UV + Pyrekordbox

Setup professionnel VS Code pour développer avec `uv` et `pyrekordbox`.

## ✨ Fonctionnalités

✅ **Auto-format à la sauvegarde** - Ruff formate ton code instantanément  
✅ **Lint instantané** - Erreurs affichées en temps réel  
✅ **Debug 1-clic** - Lance ton code avec F5  
✅ **Reload automatique** - Détecte les changements Rekordbox  

## 🚀 Installation (2 minutes)

### 1. Installe les extensions essentielles

VS Code te proposera d'installer les extensions recommandées au premier lancement. Sinon :

```bash
# Extensions obligatoires
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension charliermarsh.ruff
code --install-extension ms-python.debugpy

# Extensions recommandées (optionnel mais top)
code --install-extension usernamehw.errorlens
code --install-extension eamodio.gitlens
code --install-extension pkief.material-icon-theme
```

### 2. Copie les fichiers de config

Les fichiers `.vscode/` sont déjà configurés dans ton projet :

```
.vscode/
├── settings.json      # Config principale
├── launch.json        # Configurations de debug
├── tasks.json         # Tâches rapides (Ctrl+Shift+B)
└── extensions.json    # Extensions recommandées
```

### 3. Initialise uv et installe les dépendances

```bash
# Initialise le projet avec uv
uv init

# Installe pyrekordbox + outils dev
uv add pyrekordbox
uv add --dev ruff pytest pytest-cov mypy

# Active le venv
source .venv/bin/activate  # macOS/Linux
# ou
.venv\Scripts\activate     # Windows
```

### 4. Sélectionne l'interpréteur Python

1. `Cmd+Shift+P` → "Python: Select Interpreter"
2. Choisis `.venv/bin/python`

**C'est tout ! 🎉**

## 🎯 Utilisation

### Auto-format & Lint

- **Sauvegarde un fichier** → Ruff formate automatiquement
- **Erreurs en temps réel** → Soulignées en rouge dans l'éditeur
- **Fix rapide** : `Cmd+.` sur une erreur → "Fix with Ruff"

### Debug 1-clic

1. Ouvre ton fichier Python
2. Appuie sur **F5**
3. Choisis le mode de debug :
   - 🚀 Debug: Fichier actuel
   - 🎵 Pyrekordbox: Main Script
   - 🧪 Pytest: Tous les tests

**Breakpoints** : Clique dans la marge à gauche de ton code

### Tâches rapides

`Cmd+Shift+B` pour lancer une tâche :

- 📦 UV: Sync dependencies
- 🧪 Run: All Tests
- ⚡ Ruff: Format all
- 🎵 Pyrekordbox: Run main
- 🧹 Clean: Cache & artifacts

## 🔥 Tips Pro

### 1. Raccourcis clavier essentiels

- `F5` : Lancer le debug
- `Cmd+Shift+P` : Palette de commandes
- `Cmd+.` : Quick fix (auto-correction)
- `Shift+Alt+F` : Formater le fichier
- `Cmd+Shift+B` : Lancer une tâche

### 2. Reload automatique Rekordbox

Les fichiers `.rekordbox` sont détectés automatiquement. Quand Rekordbox modifie sa DB :

1. VS Code recharge le fichier
2. Si ton script est en mode watch, il se relance
3. Aucune action manuelle nécessaire

### 3. IntelliSense surpuissant

Pylance te donne :
- Autocomplétion intelligente
- Type hints inline
- Documentation au survol
- Go to definition (`F12`)
- Find all references (`Shift+F12`)

### 4. Tests automatiques

Dès que tu sauvegardes un fichier :
- Les tests se découvrent automatiquement
- Les résultats s'affichent dans la sidebar "Testing"
- Lance tous les tests : clic sur le bouton ▶️

## 📁 Structure recommandée

```
djbot/
├── .vscode/              # Config VS Code (déjà setup)
├── src/
│   └── backend/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_main.py
├── pyproject.toml        # Config uv + ruff
├── .python-version       # Version Python (créé par uv)
└── README.md
```

## ⚙️ Configuration Ruff

Ruff est configuré dans `pyproject.toml` :

- **Line length** : 88 caractères (style Black)
- **Target** : Python 3.11+
- **Auto-fix** : Activé pour tout
- **Import sorting** : Style Black (isort intégré)

Rules activées :
- `E/W` : pycodestyle (PEP 8)
- `F` : pyflakes (erreurs logiques)
- `I` : isort (imports)
- `B` : bugbear (bugs courants)
- `UP` : pyupgrade (syntaxe moderne)

## 🐛 Troubleshooting

### Ruff ne formate pas à la sauvegarde

1. Vérifie que l'extension Ruff est installée
2. `Cmd+Shift+P` → "Developer: Reload Window"
3. Vérifie dans settings : `"editor.formatOnSave": true`

### IntelliSense ne fonctionne pas

1. Sélectionne le bon interpréteur : `.venv/bin/python`
2. Recharge la fenêtre : `Cmd+Shift+P` → "Reload Window"
3. Vérifie que Pylance est activé : `"python.languageServer": "Pylance"`

### Les tests ne se découvrent pas

1. Vérifie que pytest est installé : `uv add --dev pytest`
2. Structure correcte : fichiers `test_*.py` dans `tests/`
3. Active la découverte : `"python.testing.pytestEnabled": true`

## 📚 Ressources

- [UV Documentation](https://github.com/astral-sh/uv)
- [Pyrekordbox](https://github.com/dylanljones/pyrekordbox)
- [Ruff](https://docs.astral.sh/ruff/)
- [VS Code Python](https://code.visualstudio.com/docs/python/python-tutorial)

---

**Setup créé pour le développement professionnel Python avec uv + pyrekordbox** 🎵