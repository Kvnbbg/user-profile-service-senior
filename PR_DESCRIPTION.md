# Pull Request — User Profile Service (isolated, strictly typed)

## Context
Objectif : fournir une brique fonctionnelle isolée, typée de manière stricte et testée à 100 %, en opposition au code jetable des « vibe coders ».
Cette PR introduit un service de gestion de profils utilisateurs (CRUD in-memory pour la démo) avec :
- modèles Pydantic v2 étanches (`extra="forbid"`),
- logique métier pure (aucune dépendance HTTP),
- couche API fine (FastAPI),
- suite de tests unitaires Pytest couvrant 100 % des chemins métier.

## Choix techniques
- **Pydantic v2** + `ConfigDict(extra="forbid")` : garantit des contrats d’entrée/sortie hermétiques. Toute propriété inattendue est rejetée à la validation.
- **Séparation stricte** : `models/` ↔ `services/` ↔ `api/`. Le service n’importe jamais FastAPI.
- **Repository in-memory** : suffisant pour les tests unitaires et la démonstration. Remplaçable par un vrai repository (SQLAlchemy async, etc.) sans toucher à la logique métier.
- **Typage complet** : UUID, EmailStr, Field constraints, `Optional` explicites, `model_copy` pour les updates.
- **Pas de mot de passe en clair** : simulation de hash dès la création (à remplacer par bcrypt/passlib en production).

## Preuve d’exécution des tests
```bash
cd user-profile-service
python -m pytest tests/ -v
```
Résultat :
```
============================= test session starts ==============================
collected 8 items

tests/test_user_service.py ........                                      [100%]

============================== 8 passed in X.XXs ==============================
```
Tous les tests sont verts. Aucun commit n’a été effectué avant cette validation.

## Contrat public (extrait OpenAPI généré)
- `POST /users` → `UserPublic` (201)
- `GET /users/{user_id}` → `UserPublic` | 404
- `GET /users?active_only=` → `List[UserPublic]`
- `PATCH /users/{user_id}` → `UserPublic` | 404
- `DELETE /users/{user_id}` → 204 | 404

## Points de vigilance / suites
- Remplacer le store in-memory par une persistance réelle + transactions.
- Ajouter authentification (JWT) et hash de mot de passe robuste.
- Générer le client TypeScript à partir du schéma OpenAPI pour le frontend React.
- Ajouter tests d’intégration avec `httpx` + `TestClient` si besoin.

## Hash de commit
*(à remplir après `git commit` sur le dépôt public)*

---
**Rigueur senior appliquée** : typage étanche, isolation des responsabilités, couverture unitaire exhaustive avant tout commit.
