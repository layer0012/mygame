class gameCharacter:
    
    def __init__(self,name='unknown hero',health=150,level=1,weapon='shortsword'):
        self.name = name
        self.health = health
        self.level = level
        self.weapon = weapon
        
    def __str__(self,name='unknown hero',health=150,level=1,weapon='shortsword'):
        return(f'{self.name}|{self.health} health|level {self.level}|weapon:{self.weapon}')
    
    def takeDamage(self,amount):
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            pass
        print(f'{self.name} took {amount} damage! health is now {self.health}')
        
    def basicStrike(self,amount):
        pass

class warlockClass(gameCharacter):
    
    def __init__(self, name='unknown hero', health=100,mana = 25, level=1, weapon='staff'):
        super().__init__(name, health, level, weapon)
        self.mana = mana
        
    def __str__(self, name='unknown hero', health=100,mana = 25, level=1, weapon='staff'):
        return(f'{self.name}|{self.health} health|{self.mana} mana|level {self.level}|weapon:{self.weapon}')
    
    def drainLife(self,amount):
        if self.mana < 5:
            print('insufficient mana')
        self.health += amount
        self.mana -= 5
        if self.health > 100:
            self.health = 100
        print(f'current health: {self.health}')
        print(f'current mana:{self.mana}')

class evilGobby(gameCharacter):
    def __init__(self, name='evil gobby', health=200, level=2, weapon='glock'):
        super().__init__(name, health, level, weapon)