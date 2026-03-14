import tkinter as tk
from tkinter import ttk
import numpy as np
import random
import copy
import time

class Carres:
    """
    Contient les valeurs des 9x carrés du sudoku
    0 1 2
    """
    def __init__(self):
        self.carres = [set() for i in range(9)]

    @staticmethod
    def index(x, y):
        """
        Retourne l'index du carré 3x3 en fonction des coordonnées
        de la case du sudoku
        """
        return x // 3 + 3 * (y // 3)

    def lit(self, x, y):
        """
        Retourne le set() de valeurs déjà definies dans un carre 3x3 pour une case donnee
        """
        index = self.index(x, y)
        return self.carres[index]

    def ecrit(self, x, y, value):
        """
        Ajoute la valeur choisie pour une case dans le carre 3x3 correspondant
        """
        index = self.index(x, y)
        self.carres[index].add(value)


class Colonnes:
    def __init__(self):
        # le sudoku est initialise avec la valeur 0 dans toutes les cases
        self.colonnes = [[0] * 9 for i in range(9)]

    def ecrit(self, x, y, val):
        """
        Ajoute la valeur choisie pour une case dans la colonne contenant la case
        """
        self.colonnes[y][x] = val

    def lit(self, index):
        """
        Retourne une colonne de la matrice du sudoku
        """
        return self.colonnes[index]


class Lignes:
    def __init__(self):
        # le sudoku est initialise avec la valeur 0 dans toutes les cases
        self.lignes = [[0] * 9 for i in range(9)]

    def ecrit(self, x, y, val):
        self.lignes[y][x] = val

    def lit(self, index):
        """
        Retourne une ligne de la matrice du sudoku
        """
        return self.lignes[index]

    @property
    def valeurs(self):
        """
        Retourne toute la grille du sudoku sous forme de lignes
        """
        return self.lignes


class NouvelleGrille:
    """
    La classe remplit une grille de sudoku 9x9
    La grille est stockée sous 3x formes differentes
    pour accélerer l'algorithme
    """
    def __init__(self):
        # on initialise le meme contenu dans toutes les formes de stockage
        self.colonnes = Colonnes()
        self.lignes = Lignes()
        self.carres = Carres()
        try:  # le remplissage aleatoire peut ne pas avoir de solution
            for y in range(9):
                ligne = self.lignes.lit(y)
                for x in range(len(ligne)):
                    colonne = self.colonnes.lit(x)
                    carre = self.carres.lit(x, y)
                    # on choisit un nombre au hasard parmi les choix restants
                    alea = self.tirage_dirige(ligne, colonne, carre)
                    # on met a jour au fur et a mesure les 3x formes de stockage de la grille
                    ligne[x] = colonne[y] = alea
                    carre.add(alea)
        except IndexError:  # on intercepte une erreur qui se produite si il n'y a pas de solution
            # on recommence au debut
            NouvelleGrille.__init__(self)

    @staticmethod
    def tirage_dirige(ligne, colonne, carre):
        # on cree un set() qui contient l'ensemble des valeurs deja utilisees
        chiffres_utilises = carre.union(ligne + colonne)
        # on ne garde que les chiffres entre 1 et 9 qui ne sont pas deja utilises
        choix_restant = set(range(1, 10)).difference(chiffres_utilises)
        # on retourne une valeur aleatoirement choisie dans la liste restante
        # si le probleme n'a pas de solution, une erreur va etre levee
        return random.choice(list(choix_restant))


# initialisation de la variable temps_debut pour obtenir le temps nécessaire à la résolution
temps_debut = 0

# création des cases
tab_cases = [[None]*9 for k in range(9)]
tab_a_remplir = np.full((9, 9), 1)

grille = NouvelleGrille()
sudoku = []
for i in grille.lignes.valeurs:
    sudoku.append(i)
grille_tab = copy.deepcopy(grille.lignes.valeurs)


def grille_a_trou(sudoku):
    """retire de manière aléatoire des nombres dans le sudoku"""
    for x in range(30):
        trou = random.randint(0,80)
        ligne1 = trou // 9
        colonne1 = trou % 9
        sudoku[ligne1][colonne1] = 0
    return sudoku


grille_a_trou(sudoku)

# création du menu
menu = tk.Tk(className="Menu")
menu.geometry('500x500')
cadre = tk.Frame(menu, height=500, width=500, bg="#C8EDED")
cadre.pack(fill='both', expand=True)
titre = tk.Label(cadre, font=('Helvetica 28'), text="Sudoku")
titre.pack(pady=100)


def nouvelle_partie():
    """fait apparaître la grille au début du jeu"""
    global temps_debut
    menu.withdraw()
    fenetre.deiconify()
    temps_debut = time.time()


nouvelle_partie = ttk.Button(cadre, text="Nouvelle Partie", style='TButton', command=nouvelle_partie)
nouvelle_partie.pack(pady=20)


def retour():
    fenetre.withdraw()
    menu.deiconify()


# création de la fenêtre
fenetre = tk.Tk(className="Sudoku")
fenetre.size = (1000, 500)
fenetre.withdraw()

# définition de la grille (avec ses dimensions)
largeur_grille = 500
hauteur_grille = 500

# création des lignes et sous lignes
y = hauteur_grille / 3
val_l = largeur_grille // 9
val_h = hauteur_grille // 9

grille_jeu = tk.Canvas(fenetre, width=largeur_grille, height=hauteur_grille, highlightthickness=3, highlightbackground="black", bg='white')
grille_jeu.grid(row=0, column=1)

# création des cases comme objets cliquables, création 
# des lignes de la grille et affichage des nombres sur les cases
for i in range(9):
    for j in range(9):
        case = tk.Canvas(grille_jeu, width=val_l, height=val_h, highlightthickness=1, highlightbackground="black", bg='white')
        case.grid(row=i, column=j)
        if i == 2 or i == 5:
            case.create_line(0, val_l, val_l, val_h, fill="black", width=2)
        if j == 2 or j == 5:
            case.create_line(val_l, 0, val_l, val_h, fill="black", width=2)
        tab_cases[i][j] = case
        if sudoku[i][j] != 0:
            case.create_text(val_l / 2, val_h / 2, text=str(sudoku[i][j]))


def ajouter_nombre(event):
    """permet d'initialiser chaque case 'déssinée' en tant que
    case 'cliquable' et indique la case séléctionée par une couleur"""
    global case_selectionnee
    canvas = event.widget
    couleur_fond = canvas.cget("bg")
    canvas.create_text(val_l / 2, val_h / 2, text="")
    if couleur_fond == "white":
        canvas.config(bg='#C8EDED')
    case_selectionnee = canvas


def modifiable():
    """permet de séparer les cases "modifiables"
    des cases générées par le jeu (non modifiables)"""
    global sudoku, tab_a_remplir
    for i in range(9):
        for j in range(9):
            if sudoku[i][j] == 0:
                tab_a_remplir[i][j] = 0


modifiable()


case_selectionnee = None


def annuler():
    """permet de retirer un chiffre de la grille
    si le joueur a fait une erreur"""
    global case_selectionnee, tab_a_remplir, tab_cases
    for x in range(len(tab_cases)):
        for y in range(len(tab_cases[x])):
            if tab_cases[x][y].cget("bg") == '#C8EDED' or tab_cases[x][y].cget("bg") == '#FF6972':
                coordonnees = x, y
    if tab_a_remplir[coordonnees] == 0:
        case_selectionnee.delete('all')
        case_selectionnee.config(bg='white')


def sauvegarder():
    """permet de sauvegarder la partie en cours afin de la 
    reprendre plus tard"""
    global sudoku, grille_sauvegarde
    grille_sauvegarde = []
    for i in range(9):
        grille_sauvegarde.append([])
        for j in range(9):
            grille_sauvegarde[i].append(sudoku[i][j])
    return grille_sauvegarde


def charger():
    """permet de charger une partie commencée précedement
    afin de la continuer"""
    global grille_sauvegarde, case
    for i in range(9):
        for j in range(9):
            case.delete('all')
            case.create_text(val_l / 2, val_h / 2, text=str(grille_sauvegarde[i][j]))
    menu.withdraw()
    fenetre.deiconify()


def select_autre_case(event):
    """fait en sorte que si on sélectionne une case et qu'on
    en sélectionne une autre, la case précedente redevient blanche"""
    canvas = event.widget
    for i in range(len(tab_cases)):
        for j in range(len(tab_cases)):
            if tab_cases[i][j] != canvas:
                tab_cases[i][j].config(bg="white")


def nouvelle_selection(event):
    """applique les fonctions ajouter_nombre et select_autre_case
    pour qu'elles s'éxecutent dans l'ordre"""
    ajouter_nombre(event)
    select_autre_case(event)


for ligne2 in range(9):
    for colonne2 in range(9):
        tab_cases[ligne2][colonne2].bind('<Button-1>', nouvelle_selection)


def bouton_clique(event):
    """stocke le nombre affiché sur le dernier bouton_nombre qui a été cliqué
    afin de savoir quel nombre est présent sur la case sélectionnée"""
    global nombre_a_verifier
    bouton_a_garder = event.widget
    nombre_a_verifier = int(bouton_a_garder.cget("text"))


def verification(event):
    """parcourt le tableau sudoku, et à chaque nombre entré par le joueur, 
    le compare à ses coordonnées dans grille_tab, s'il est correct, la case
    devient non modifiable, si non, colorie la case en rouge"""
    global nombre_a_verifier, tab_cases, tab_a_remplir, sudoku, grille_tab, compteur_erreurs
    compteur_erreurs = 0
    for x in range(len(tab_cases)):
        for y in range(len(tab_cases[x])):
            if tab_cases[x][y].cget("bg") == '#C8EDED':
                if grille_tab[x][y] == nombre_a_verifier:
                    sudoku[x][y] = nombre_a_verifier
                    tab_a_remplir[x][y] = 1
                else:
                    tab_cases[x][y].config(bg='#FF6972')
                    compteur_erreurs += 1
    if sudoku == grille_tab:
        fin_du_jeu()


def bouton_nombre(event):
    """lorqu'un bouton est cliqué, si la case est modifiable,
    affiche le nombre sur la case sélectionnée"""
    global case_selectionnee, nombre, tab_a_remplir, tab_cases
    bouton = event.widget
    nombre = bouton.cget("text")
    couleur = case_selectionnee.cget("bg")
    coordonnees_x = 0
    coordonnees_y = 0
    for x in range(len(tab_cases)):
        for y in range(len(tab_cases[x])):
            if tab_cases[x][y].cget("bg") == '#C8EDED':
                coordonnees_x = x
                coordonnees_y = y
    if tab_a_remplir[coordonnees_x][coordonnees_y] == 0:
        case_selectionnee.delete('all')
        if couleur == "#C8EDED":
            case_selectionnee.create_text(val_l / 2, val_h / 2, text=nombre)


def nombres_boutons(event):
    """applique les 3 fonctions bouton_nombre, bouton_clique
    et  verification pour qu'elles s'éxécutent dans l'ordre"""
    bouton_nombre(event)
    bouton_clique(event)
    verification(event)


# creation de la page de fin
fin = tk.Tk(className="Fin")
fin.geometry('500x500')
fin.withdraw()
cadre2 = tk.Frame(fin, height=500, width=500, bg="#C8EDED")
cadre2.pack(fill='both', expand=True)
chiffre_chrono = tk.Label(cadre2, font=('Helvetica 20'), text="Temps:")
chiffre_chrono.pack(pady=100)
nbr_erreur = tk.Label(cadre2, font=('Helvetica 20'), text="Nombre d'erreurs effectuées:")
nbr_erreur.pack(pady=100)
titre = tk.Label(cadre2, font=('Helvetica 28'), text="Fin de jeu")
titre.pack(pady=100)


def fin_du_jeu():
    global compteur_erreurs
    fenetre.withdraw()
    temps_fin = time.time()
    temps_ecoule = temps_fin - temps_debut
    minutes = int(temps_ecoule // 60)
    secondes = int(temps_ecoule % 60)
    chiffre_chrono.config(text="Temps écoulé:" + str(minutes)+ "min" + str(secondes) + "sec")
    nbr_erreur.config(text="Nombre d'erreurs effectuées:" + str(compteur_erreurs))
    fin.deiconify()


# création des boutons + placement
style = ttk.Style()
style.configure('TButton', font=('Helvetica ', 20), borderwidth='4')
style.map('TButton', foreground=[('active', '!disabled', 'blue')], background=[('active', 'white')])

fonctions = ttk.Frame(fenetre, width=100, height=100)
fonctions.grid(row=0, column=0)
bouton_retour = ttk.Button(fonctions, text="Retour", style='TButton', command=retour)
bouton_retour.grid(row=0, column=0, pady=20)
bouton_annuler = ttk.Button(fonctions, text="Annuler", style='TButton', command=annuler)
bouton_annuler.grid(row=1, column=0, pady=20)
bouton_sauvegarder = ttk.Button(fonctions, text="Sauvegarder", style='TButton', command=sauvegarder)
bouton_sauvegarder.grid(row=2, column=0, pady=20)
bouton_quitter = ttk.Button(fonctions, text="Quitter", style='TButton', command=quit)
bouton_quitter.grid(row=3, column=0, pady=20)
bouton_charger = ttk.Button(cadre, text="Charger", style='TButton', command=charger)
bouton_charger.pack()


boutons = ttk.Frame(fenetre, width=300, height=300)
boutons.grid(row=0, column=2)

bouton_1 = tk.Button(boutons, text="1", width=10, height=5)
bouton_1.grid(row=0, column=0)
bouton_2 = tk.Button(boutons, text="2", width=10, height=5)
bouton_2.grid(row=0, column=1)
bouton_3 = tk.Button(boutons, text="3", width=10, height=5)
bouton_3.grid(row=0, column=2)
bouton_4 = tk.Button(boutons, text="4", width=10, height=5)
bouton_4.grid(row=1, column=0)
bouton_5 = tk.Button(boutons, text="5", width=10, height=5)
bouton_5.grid(row=1, column=1)
bouton_6 = tk.Button(boutons, text="6", width=10, height=5)
bouton_6.grid(row=1, column=2)
bouton_7 = tk.Button(boutons, text="7", width=10, height=5)
bouton_7.grid(row=2, column=0)
bouton_8 = tk.Button(boutons, text="8", width=10, height=5)
bouton_8.grid(row=2, column=1)
bouton_9 = tk.Button(boutons, text="9", width=10, height=5)
bouton_9.grid(row=2, column=2)


bouton_1.bind('<Button-1>', nombres_boutons)
bouton_2.bind('<Button-1>', nombres_boutons)
bouton_3.bind('<Button-1>', nombres_boutons)
bouton_4.bind('<Button-1>', nombres_boutons)
bouton_5.bind('<Button-1>', nombres_boutons)
bouton_6.bind('<Button-1>', nombres_boutons)
bouton_7.bind('<Button-1>', nombres_boutons)
bouton_8.bind('<Button-1>', nombres_boutons)
bouton_9.bind('<Button-1>', nombres_boutons)

fenetre.mainloop()


# sources
# https://www.tutorialspoint.com/how-to-add-text-inside-a-tkinter-canvas
# https://www.tutorialspoint.com/creating-a-labelframe-inside-a-tkinter-canvas#:~:text=Tkinter%20provides%20many%20built-in,a%20frame%20or%20any%20container.
# https://stackoverflow.com/questions/43729836/python-tkinter-canvas-inside-canvas
# https://stackoverflow.com/questions/66884410/always-keep-a-widget-on-top-of-the-others-in-tkinter
# https://www.w3resource.com/numpy/array-creation/empty.php
# https://stackoverflow.com/questions/47423318/python-tkinter-placing-buttons-in-frame
# https://docs.python.org/fr/3/library/time.html
# https://docs.python.org/3/library/copy.html
