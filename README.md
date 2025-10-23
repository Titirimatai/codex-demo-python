# codex-demo-python

Petit projet Python prêt à pousser sur GitHub pour tester l'autocomplétion/IA (Copilot/Codex).

## Ce que tu as ici
- **Lib** : un mini module `codex_demo` avec une calculatrice et une mini CLI.
- **Tests** : `pytest` qui couvre les fonctions principales.
- **Qualité** : `black`, `isort`, `flake8` via **pre-commit**.
- **CI** : workflow GitHub Actions pour lint + tests sur 3 versions de Python.
- **Makefile** : commandes rapides pour dev feignant mais efficace.

## Démarrage rapide

```bash
# 1) Crée un venv et installe
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -e .[dev]
pre-commit install

# 2) Lancer les tests
pytest -q

# 3) Formater / Linter
make fmt
make lint

# 4) Utiliser la CLI
codex-demo add 40 2
codex-demo fibo 10
```

## Publier sur GitHub

1. Crée un repo vide sur GitHub (sans README).
2. Dans ce dossier :
   ```bash
   git init -b main
   git add .
   git commit -m "chore: bootstrap codex-demo-python"
   git remote add origin <URL_DE_TON_REPO>
   git push -u origin main
   ```

## Idées pour jouer avec Copilot/Codex
- Ajouter une commande `prime <n>` pour la liste des nombres premiers ≤ n.
- Implémenter une fonction `matrix_multiply(A, B)` avec tests property-based (hypothesis).
- Écrire une classe `Rational(p, q)` avec simplification automatique.

Bon, maintenant amuse-toi à compléter le code en laissant l'IA faire 80% du taf. 💅
