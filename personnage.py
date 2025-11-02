from tabulate import tabulate
class Personnage:
    def_init_(self, nom, classe, niveau, point_de_vie, force, intelligence):
        self.nom = nom
        self.classe = classe
        self.niveau = niveau
        self.point_de_vie = point_de_vie
        self.force = force
        self.intelligence = intelligence
        
        print(tabulate(table, tablefmt="fancy_grid"))
        
    def afficher_info(self):
        print(f"Nom: {self.nom}")
        print(f"Classe: {self.classe}")
        print(f"Niveau: {self.niveau}")
        print(f"Point_de_vie: {self.point_de_vie}")
        print(f"Force: {self.force}")
        print(f"Intelligence: {self.intelligence}")
        
   def attaquer(self, cible):
       if self.arme:
           print(f"{self, nom} attaque{cible, nom} avec {self.arme.nom}!")
           degats = self.force * 2 + self.arme.degats
       else:
           print(f"{self, nom} attaque{cible, nom}!")
           degats = self.force*2
           
      cible.subir_degats(degats)
       
   def subir_degats(self, degats):
       self.point_de_vie -> degats
       print(f"{self, nom} subit{degats} points de dégats!")
   