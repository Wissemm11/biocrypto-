ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# 1. CESAR

def cesar_chiffrer(message, k):
    mot_chiffre = ""
    for alphabet in message:
        position = ALPHABET.index(alphabet)
        mot_chiffre += ALPHABET[(position + k) % 26]
    return mot_chiffre

def cesar_dechiffrer(message, k):
    return cesar_chiffrer(message, -k)

def cesar_force_brute(message):
    for k in range(1, 26):
        mot = cesar_dechiffrer(message, k)
        print("Cle", k, ":", mot)

# 2. SUBSTITUTION

def sub_chiffrer(message, cle):
    mot = ""
    for alphabet in message:
        position = ALPHABET.index(alphabet)
        mot += cle[position]
    return mot 

def sub_dechiffrer(message, cle):
    mot = ""

    for alphabet in message:
        position = cle.index(alphabet)
        mot += ALPHABET[position]

    return mot 

# 3. TRANSPOSITION

def transposition_chiffrer(message, mot_cle):

    n = len(mot_cle)

    # Ajouter des X si necessaire
    while len(message) % n != 0:
        message += "X"

    # Construire le tableau
    tableau = []

    for i in range(0, len(message), n):
        ligne = message[i:i+n]
        tableau.append(ligne)

    # Trouver l'ordre alphabetique des colonnes
    lettres = sorted(mot_cle)

    resultat = ""

    # Lire les colonnes
    for lettre in lettres:
        colonne = mot_cle.index(lettre)

        for ligne in tableau:
            resultat += ligne[colonne]

    return resultat



def transposition_dechiffrer(message, mot_cle):

    n = len(mot_cle)
    lignes = len(message) // n

    tableau = [[""] * n for i in range(lignes)]

    ordre = sorted(range(n), key=lambda i: mot_cle[i])

    position = 0

    for colonne in ordre:
        for ligne in range(lignes):
            tableau[ligne][colonne] = message[position]
            position += 1

    mot = ""

    for ligne in tableau:
        mot += "".join(ligne)

    return mot



#les tests

print("tester cesar:")
print(cesar_chiffrer("BONJOUR", 3))

print("\ntester substitution")
print(sub_chiffrer("ATTAQUE", "QWERTYUIOPASDFGHJKLZXCVBNM"))

print("\ntester Transposition")
print(transposition_chiffrer("RENDEZVOUSAMIDI", "PORTE"))

#avoir le flag

message = "QZAZNLHZSKJZ"
# dechiffrer la substitution 
couche1 = sub_dechiffrer(message, "XDFLPUQSKOMITGCAYJWNVHRZBE")
print("\nmessage aprés dechiffrement (substitution):", couche1)

#dechiffrer la Transposition
couche2 = transposition_dechiffrer(couche1, "MOULIN")
print("\nmessage aprés dechiffrement: (transposition)", couche2)

#dechiffrer cesar
cesar_force_brute(couche2)

