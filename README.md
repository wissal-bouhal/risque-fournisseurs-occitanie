# Risque fournisseurs : les acheteurs publics d'Occitanie

**Dans quelle mesure les acheteurs publics d'Occitanie sont-ils exposés à la concentration de leurs marchés sur des fournisseurs fragiles ?**

Quand une mairie ou un hôpital dépend beaucoup d'un seul fournisseur, les difficultés de ce fournisseur peuvent perturber le service rendu. Ce projet repère les acheteurs qui cumulent deux signaux : une forte dépendance et un fournisseur fragile.

**[Voir le tableau de bord interactif sur Tableau Public](https://public.tableau.com/app/profile/wissal.bouhal/viz/Risquefournisseurs-acheteurspublicsdOccitanie/Tableaudebord)**

**[Essayer l'application Streamlit](https://risque-fournisseurs-occitanie.streamlit.app)**

![Tableau de bord](tableau_de_bord.png)

## Résultats principaux

- **23 acheteurs sur 772** sont exposés, pour **261 M€** de contrats avec leur premier fournisseur.
- 7 ont un risque élevé et 16 sont à surveiller.
- 43 acheteurs confient au moins la moitié du montant de leurs contrats à un seul fournisseur.
- Un même fournisseur peut toucher plusieurs acheteurs : Swile est le premier fournisseur de 3 acheteurs exposés.

Ce sont des signaux d'alerte, pas des prévisions de défaillance.

## Méthode

1. **Nettoyer les données** : garder la dernière version de chaque contrat, supprimer les doublons et écarter les montants aberrants ou suspects.
2. **Choisir la région** : 78 353 contrats en Occitanie de 2024 à 2026, pour 49,6 milliards d'euros.
3. **Mesurer la dépendance** : part du premier fournisseur dans le montant des contrats de chaque acheteur ayant au moins 10 contrats.
4. **Mesurer la fragilité** : procédures collectives et pertes financières des 17 083 fournisseurs.
5. **Croiser les deux** pour obtenir un niveau de risque.

| Risque | Règle | Acheteurs |
| --- | --- | ---: |
| Élevé | part d'au moins 25 % et fragilité forte, ou part d'au moins 50 % et fragilité moyenne | 7 |
| À surveiller | part de 25 à 50 % et fragilité moyenne | 16 |
| À vérifier | part d'au moins 25 % et fragilité inconnue | 32 |
| Limité | autres cas | 717 |

- **Fragilité forte** : liquidation ou redressement judiciaire depuis 2024.
- **Fragilité moyenne** : sauvegarde, ou pertes aux deux derniers bilans.
- **Fragilité inconnue** : ni procédure, ni bilan trouvé.

## Données

| Source | Contenu | Fichier attendu dans `data/` |
| --- | --- | --- |
| [DECP consolidées](https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-consolidees-format-tabulaire) | contrats publics | `decp.parquet` |
| [BODACC](https://www.data.gouv.fr/datasets/bodacc) | procédures collectives publiées du 01/01/2024 au 27/12/2026 | `bodacc.parquet` |
| [Ratios financiers INPI/BCE](https://www.data.gouv.fr/datasets/ratios-financiers-bce-inpi) | résultats des entreprises | `ratios.parquet` |

Les fichiers ont été téléchargés le 28 décembre 2026. Ils sont trop volumineux pour être publiés ici. Ces sources sont mises à jour régulièrement : une version plus récente peut donner des chiffres un peu différents.

## Contenu du dépôt

| Fichier | Rôle |
| --- | --- |
| `01_exploration.ipynb` | nettoyage et choix de la région |
| `02_concentration.ipynb` | dépendance des acheteurs |
| `03_fragilite.ipynb` | fragilité des fournisseurs |
| `04_risque.ipynb` | croisement et niveau de risque |
| `app.py` | application Streamlit : filtres et fiche par acheteur |
| `tableau_de_bord.xlsx` | résultats des 772 acheteurs |

**Outils :** Python, SQL (DuckDB), pandas, matplotlib, Tableau, Streamlit.

## Lancer le projet

```bash
pip install -r requirements.txt
streamlit run app.py
```

L'application fonctionne directement avec `tableau_de_bord.xlsx`. Pour relancer les notebooks, il faut d'abord placer les trois fichiers de données dans le dossier `data/`, puis les exécuter dans l'ordre, de 01 à 04.

## Limites

- Les montants sont ceux des contrats attribués, pas les sommes réellement payées.
- Quand un contrat a plusieurs fournisseurs, son montant est partagé à parts égales.
- Certains montants suspects, écartés par prudence, peuvent correspondre à de vrais grands contrats.
- Environ 41 % des fournisseurs n'ont pas de bilan disponible.
- La situation judiciaire retenue est la plus grave depuis 2024, même si elle est terminée.
- Les seuils (10 contrats, 25 % et 50 %) sont des choix de l'étude.

## Auteure

Wissal Bouhal, MSc Data Science & AI, TBS Education.
