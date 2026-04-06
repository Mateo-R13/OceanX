from random import randint
import pyxel
import time

class Elon:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def deplacer(self):
        if pyxel.btn(pyxel.KEY_RIGHT):
            if (self.x < 120) :
                self.x = self.x + 2
        if pyxel.btn(pyxel.KEY_LEFT):
            if (self.x > 0) :
                self.x = self.x - 2
        if pyxel.btn(pyxel.KEY_DOWN):
            if (self.y < 120) :
                self.y = self.y + 2
        if pyxel.btn(pyxel.KEY_UP):
            if (self.y > 0) :
                self.y = self.y - 2

    def draw(self):
        pyxel.blt(self.x, self.y, 0, 0, 32, 16, 24, 2)
        

class Bitcoin:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True

    def is_alive(self):
        return self.alive

    def deplacer(self):
        if self.y < 128:
            self.y = self.y + 2
        else:
            self.alive = False

    def draw(self):
        coeff = pyxel.frame_count // 3 % 3
        pyxel.blt(self.x, self.y, 0, 0, 8*coeff, 8, 8, 2) 

class Bombe:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True

    def is_alive(self):
        return self.alive

    def deplacer(self):
        if self.y < 128:
            self.y = self.y + 2
        else:
            self.alive = False

    def draw(self):
        pyxel.blt(self.x, self.y, 0, 0, 64, 8, 10, 2)
        
class Bulle:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True

    def is_alive(self):
        return self.alive

    def deplacer(self):
        if self.y < 128:
            self.y = self.y + 1
        else:
            self.alive = False

    def draw(self):
        pyxel.blt(self.x, self.y, 0, 8, 0, 8, 8, 2)
        
class Disparition:

    def __init__(self, x, y, r):
        self.x = x
        self.y = y
        self.r = r
        self.alive = True

    def is_alive(self):
        return self.alive

    def mouvement(self):
        if self.r<5:                
            self.r = self.r + 1     
        else:
            self.alive = False

    def draw(self):
        pyxel.circb(self.x, self.y, self.r, 8 + (self.r)%5)
        
class Explosion:

    def __init__(self, x, y, r):
        self.x = x
        self.y = y
        self.r = r
        self.alive = True

    def is_alive(self):
        return self.alive

    def mouvement(self):
        if self.r<5:                
            self.r = self.r + 1    
        else:
            self.alive = False

    def draw(self):
        pyxel.circb(self.x, self.y, self.r, 10 + (self.r)%5)
        
class Jeu:

    def __init__(self):
        pyxel.init(128, 128, title = "Ocean X")
        self.elon = Elon(60, 60)
        self.liste_bitcoins = []
        self.liste_disparitions = []
        self.liste_bombes = []
        self.liste_explosions = []
        self.liste_bulles = []
        self.score = 0
        self.vie = 1
        pyxel.load("graphismes.pyxres") 
        pyxel.run(self.update, self.draw)

    def update(self):
        if self.vie > 0:
            self.elon.deplacer()
        
            if pyxel.frame_count % 15 == 0:
                self.liste_bitcoins.append(Bitcoin(randint(0, 120), 0))
            
            if pyxel.frame_count % 10 == 0:
                self.liste_bulles.append(Bulle(randint(0, 120), 0))
            
            if pyxel.frame_count % 40 == 0:
                self.liste_bombes.append(Bombe(randint(0, 120), 0))

            for bitcoin in self.liste_bitcoins:
                bitcoin.deplacer()
                if not bitcoin.is_alive():
                    self.liste_bitcoins.remove(bitcoin)
        
            for bombe in self.liste_bombes:
                bombe.deplacer()
                if not bombe.is_alive():
                    self.liste_bombes.remove(bombe)
            
            for bulle in self.liste_bulles:
                bulle.deplacer()
                if not bulle.is_alive():
                    self.liste_bulles.remove(bulle)

            for bitcoin in self.liste_bitcoins:
                xe = self.elon.x
                ye = self.elon.y
                xb = bitcoin.x
                yb = bitcoin.y
                if xe <= xb + 11 and xe > xb - 11 and ye <= yb + 8 and ye > yb - 24:
                    self.liste_bitcoins.remove(bitcoin)
                    self.liste_disparitions.append(Disparition(xb+4, yb+4, 1))
                    self.score = self.score + 1
                
            for bombe in self.liste_bombes:
                xe = self.elon.x
                ye = self.elon.y
                xb = bombe.x
                yb = bombe.y
                if xe <= xb + 11 and xe > xb - 11 and ye <= yb + 8 and ye > yb - 24:
                    self.liste_bombes.remove(bombe)
                    self.liste_explosions.append(Explosion(xb+4, yb+4, 1))
                    self.vie = self.vie - 1
                
            for disparition in self.liste_disparitions:
                disparition.mouvement()
                if not disparition.is_alive():
                    self.liste_disparitions.remove(disparition)
                
            for explosion in self.liste_explosions:
                explosion.mouvement()
                if not explosion.is_alive():
                    self.liste_explosions.remove(explosion)

    def draw(self):
        if self.vie > 0:
            pyxel.rect(0,0,128,128,12)
            for bulle in self.liste_bulles:
                bulle.draw()
            self.elon.draw()
            for bitcoin in self.liste_bitcoins:
                bitcoin.draw()
            for bombe in self.liste_bombes:
                bombe.draw()
            for disparition in self.liste_disparitions:
                disparition.draw()
            for explosion in self.liste_explosions:
                explosion.draw()
            pyxel.text(25, 1 , str(self.score)+"btc", 7)
            pyxel.text(1, 1 , "Score:", 7)
        else:
            pyxel.rect(0,0,128,128,0)
            pyxel.text(50, 44, "GAME OVER", 8)
            pyxel.text(10, 64, "Vous avez achete:"+str(self.score)+" Bitcoins", 7)
            pyxel.text(10, 84, "Achetez-en plus la prochaine ", 10)
            pyxel.text(50, 94, "fois !", 10)
        
Jeu()
