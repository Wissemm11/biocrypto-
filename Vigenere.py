
import unicodedata

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# Préparer le texte : majuscules et suppression des accents
def normaliser(texte):
    texte = texte.upper()
    texte = unicodedata.normalize("NFD", texte)

    resultat = ""
    for caractere in texte:
        if unicodedata.category(caractere) != "Mn":
            resultat += caractere

    return resultat


# CHIFFREMENT DE VIGENERE
def vigenere_chiffrer(message, cle):

    message = normaliser(message)
    cle = normaliser(cle)

    if not cle or any(c not in ALPHABET for c in cle):
        raise ValueError("La clé doit contenir uniquement des lettres A-Z.")

    resultat = ""
    j = 0  # Position dans la clé

    for caractere in message:

        if caractere in ALPHABET:

            # Position de la lettre du message
            M = ALPHABET.index(caractere)

            # Position de la lettre de la clé
            K = ALPHABET.index(cle[j % len(cle)])

            # Formule de Vigenere
            C = (M + K) % 26

            resultat += ALPHABET[C]

            # Avancer dans la clé uniquement pour une lettre
            j += 1

        else:
            # Recopier espaces, chiffres et ponctuation
            resultat += caractere

    return resultat


# DECHIFFREMENT DE VIGENERE
def vigenere_dechiffrer(message, cle):

    message = normaliser(message)
    cle = normaliser(cle)

    if not cle or any(c not in ALPHABET for c in cle):
        raise ValueError("La clé doit contenir uniquement des lettres A-Z.")

    resultat = ""
    j = 0

    for caractere in message:

        if caractere in ALPHABET:

            C = ALPHABET.index(caractere)
            K = ALPHABET.index(cle[j % len(cle)])

            # Formule de dechiffrement
            M = (C - K) % 26

            resultat += ALPHABET[M]

            j += 1

        else:
            resultat += caractere

    return resultat


# TEST 1
message1 = "ATTAQUE A L'AUBE"
cle1 = "CLE"

chiffre1 = vigenere_chiffrer(message1, cle1)
print("Test 1 - Chiffrement :", chiffre1)

dechiffre1 = vigenere_dechiffrer(chiffre1, cle1)
print("Test 1 - Dechiffrement :", dechiffre1)


# TEST 2
message2 = "LA CLE, 14H"
cle2 = "TP"

chiffre2 = vigenere_chiffrer(message2, cle2)
print("Test 2 - Chiffrement :", chiffre2)

dechiffre2 = vigenere_dechiffrer(chiffre2, cle2)
print("Test 2 - Dechiffrement :", dechiffre2)

#partie B

message = "RPNVRKKB"
cle = "KWXKDZM"

resultat = vigenere_dechiffrer(message, cle)

print(resultat)

#casseur


from collections import Counter

def casser_vigenere(message, longueur_cle):

    # 1. Garder uniquement les lettres
    texte = ""

    for caractere in message.upper():
        if caractere in ALPHABET:
            texte += caractere

    cle = ""

    # 2. Traiter chaque colonne
    for i in range(longueur_cle):

        colonne = texte[i::longueur_cle]

        # 3. Trouver la lettre la plus frequente
        frequences = Counter(colonne)
        lettre_frequente = frequences.most_common(1)[0][0]

        # 4. Calculer le decalage par rapport a E
        position = ALPHABET.index(lettre_frequente)
        position_e = ALPHABET.index("E")

        decalage = (position - position_e) % 26

        # 5. Transformer le decalage en lettre
        cle += ALPHABET[decalage]

    return cle

# Lire le fichier texte_casseur.txt
with open("texte_casseur.txt", "r", encoding="utf-8") as fichier:
    texte = fichier.read()

cle_trouvee = casser_vigenere(texte, 10)

print("Cle trouvee :", cle_trouvee)

message = vigenere_dechiffrer(texte, cle_trouvee)

print("Message dechiffre :")
print(message)

# Lire le fichier texte_bonus.txt
with open("texte_bonus.txt", "r", encoding="utf-8") as fichier:
    texte = fichier.read()

print("\n--- BONUS ---")

for L in range(2, 11):
    cle_bonus = casser_vigenere(texte, L)
    message_bonus = vigenere_dechiffrer(texte, cle_bonus)

    print("\nLongueur :", L)
    print("Cle trouvee :", cle_bonus)
    print("Message :", message_bonus[:200])
