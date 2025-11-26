class Phone:
    def make_call(self):
        print("Making phone call")
    def play_game(self):
        print("Playing Game")
p1=Phone()
p1.make_call()
p1.play_game()
class Phone:
    def set_color(self,color):
        self.color=color
    def set_cost(self,cost):
        self.cost=cost
    def show_color(self):
        return self.color
    def show_cost(self):
        return self.cost
p1=Phone()
p1.set_cost("BLACK")
p1.set_color(25000)
print("Phone Color:", p1.show_color())
print("Phone Cost:", p1.show_cost())


