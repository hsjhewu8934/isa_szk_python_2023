class Toaster:
    def __init__(self):
        self.level = 1
    
    def toast(self):
        print(f"Tost gotowy na poziomie {self.level}")
    
    def increase_level(self):
        if self.level < 5:
            self.level += 1
            print(f"Poziom mocy zwiększono do {self.level}")
        else:
            print("Osiagnieto maksymalny poziom mocy!")


t = Toaster()
t.toast()


t.increase_level()
t.increase_level()
t.increase_level()
t.toast()


t.increase_level()
t.increase_level()
t.increase_level()
t.toast()


del t
