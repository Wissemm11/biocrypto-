# BioCrypto – Chiffrement classique et cryptanalyse

Projet universitaire de cryptologie réalisé en Python 3. Il regroupe plusieurs algorithmes de chiffrement classiques ainsi que des méthodes de déchiffrement et de cryptanalyse.

Le projet est organisé en deux briques :

- **Brique 1 :** chiffrement de César, substitution et transposition par colonnes.
- **Brique 2 :** chiffrement de Vigenère et cassage par analyse fréquentielle.

**Technologies :** Python 3 – Aucune dépendance externe.

---

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `cryptobox.py` | Brique 1 : César, substitution et transposition par colonnes. |
| `Vigenere.py` | Brique 2 : chiffrement, déchiffrement et cassage de Vigenère. |
| `texte_casseur.txt` | Texte chiffré utilisé pour le challenge de cassage de Vigenère. |
| `texte_bonus.txt` | Texte chiffré utilisé pour le challenge bonus. |
| `README.md` | Documentation du projet. |

---

# Brique 1 : César, substitution et transposition

## 1. Chiffrement de César

Le chiffrement de César consiste à décaler chaque lettre de l'alphabet d'un nombre fixe de positions.

**Formule :**

`C = (M + k) mod 26`

Le déchiffrement utilise le décalage inverse.

La fonction `cesar_force_brute()` teste les 25 décalages possibles afin de retrouver le message original sans connaître la clé.

## 2. Chiffrement par substitution

Le chiffrement par substitution consiste à remplacer chaque lettre du message par une autre lettre selon un alphabet de substitution de 26 caractères.

- `sub_chiffrer(message, cle)` : remplace chaque lettre selon sa position dans l'alphabet.
- `sub_dechiffrer(message, cle)` : retrouve la lettre originale à partir de sa position dans l'alphabet de substitution.

## 3. Transposition par colonnes

La transposition consiste à réorganiser les lettres du message sans les remplacer.

**Chiffrement :**
1. Écrire le message dans un tableau, ligne par ligne.
2. Compléter la dernière ligne avec des `X` si nécessaire.
3. Trier les colonnes selon l'ordre alphabétique des lettres du mot-clé.
4. Lire les colonnes dans cet ordre pour obtenir le texte chiffré.

**Déchiffrement :**
1. Reconstruire le tableau à partir du texte chiffré.
2. Remettre les colonnes dans leur position d'origine.
3. Lire le tableau ligne par ligne pour retrouver le message.

## Tests réalisés

| Algorithme | Entrée | Clé | Résultat |
|---|---|---|---|
| César | `BONJOUR` | 3 | `ERQMRXU` |
| Substitution | `ATTAQUE` | `QWERTYUIOPASDFGHJKLZXCVBNM` | `QZZQJXT` |
| Transposition | `RENDEZVOUSAMIDI` | `PORTE` | `ESIEVMRZANOIDUD` |

## Challenge – Déchiffrement à plusieurs couches

Le message est constitué de trois couches de chiffrement :

1. Substitution monoalphabétique.
2. Chiffrement de César avec une clé inconnue.
3. Transposition par colonnes avec le mot-clé `MOULIN`.

Pour retrouver le message original, les opérations sont effectuées dans l'ordre inverse :

1. Déchiffrement de la transposition.
2. Recherche du décalage de César par force brute.
3. Déchiffrement de la substitution.

**Résultat obtenu :**

`ESCARGOT`

**Flag :** `BSD{ESCARGOT}`

---

# Brique 2 : Chiffrement et cryptanalyse de Vigenère

## 1. Chiffrement et déchiffrement

Le chiffrement de Vigenère est un chiffrement polyalphabétique qui utilise une clé pour effectuer différents décalages sur les lettres du message.

**Formules utilisées :**

- Chiffrement : `C = (M + K) mod 26`
- Déchiffrement : `M = (C - K) mod 26`

Le programme comprend les fonctions suivantes :

- `normaliser(texte)` : convertit le texte en majuscules et supprime les accents.
- `vigenere_chiffrer(message, cle)` : chiffre un message avec une clé donnée.
- `vigenere_dechiffrer(message, cle)` : déchiffre un message à l'aide de sa clé.

Les espaces, les chiffres et les signes de ponctuation sont conservés. La clé avance uniquement lorsqu'une lettre est traitée.

## 2. Cryptanalyse de Vigenère

La fonction `casser_vigenere(message, longueur_cle)` permet d'estimer la clé lorsque sa longueur est connue.

La méthode repose sur l'analyse fréquentielle :

1. Extraire uniquement les lettres du texte chiffré.
2. Répartir les lettres en colonnes selon la longueur de la clé.
3. Considérer chaque colonne comme un chiffrement de César.
4. Identifier la lettre la plus fréquente dans chaque colonne.
5. Supposer que cette lettre correspond à E, une lettre très fréquente en français.
6. Calculer le décalage et retrouver la lettre correspondante de la clé.
7. Assembler les lettres pour reconstruire la clé.

## 3. Challenges

### Challenge 1 – Déchiffrement avec une clé fournie

- Texte chiffré : `RPNVRKKB`
- Clé : `KWXKDZM`
- Résultat : `HTQLOLYR`

### Challenge 2 – Cassage avec une longueur de clé connue

La longueur de la clé est fixée à 10 lettres.

- Clé retrouvée : `LUPZCWWJLW`
- Le texte déchiffré obtenu est un texte français lisible commençant par :

`PENDANT DES SIECLES, LES ARMEES ONT CONFIE LEURS ORDRES A DES MESSAGERS...`

### Bonus – Recherche de la longueur de clé

Le programme teste différentes longueurs de clé, de 2 à 10, et affiche le début du texte déchiffré pour chaque longueur.

**Résultat :**

- Longueur de clé : 8
- Clé retrouvée : `QSMNNKSH`

Le texte déchiffré commence par :

`PREPARER UN BON CAFE DEMANDE PLUS D'ATTENTION QU'ON NE LE CROIT...`

La longueur 8 permet d'obtenir le premier texte clairement lisible parmi les longueurs testées.

---

# Installation et exécution

## Prérequis

- Python 3 installé.
- Aucun package externe nécessaire.

Les modules utilisés (`unicodedata` et `collections`) font partie de la bibliothèque standard de Python.

## Exécution

Ouvrir un terminal dans le dossier du projet.

**Pour la première brique :**

```bash
python cryptobox.py
```

**Pour la deuxième brique :**

```bash
python Vigenere.py
```

Sous Windows, la commande `py` peut remplacer `python`.

Les fichiers texte doivent être placés dans le même dossier que `Vigenere.py` pour permettre leur lecture par le programme.

---

# Limites des méthodes

Les algorithmes étudiés sont des méthodes classiques de cryptographie et ne sont pas adaptés à la protection moderne des données.

La force brute de César devient rapidement inefficace pour des algorithmes utilisant des espaces de clés plus importants.

La méthode de cassage de Vigenère repose sur une hypothèse statistique : la lettre la plus fréquente de chaque colonne correspond à E. Cette hypothèse peut échouer sur des textes courts ou lorsque les fréquences ne sont pas représentatives du français.

---

## Technologies utilisées

- **Langage :** Python 3
- **Modules :** `string`, `unicodedata`, `collections`
- **Environnement :** Visual Studio Code

---

*Projet universitaire réalisé dans le cadre des travaux pratiques de cryptologie.*