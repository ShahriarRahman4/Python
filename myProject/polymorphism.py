class venhicle:
    def __init__(self,Model,Brand,Component):
        self.Model = Model
        self.Brand = Brand
        self.Component = Component



class Plane(venhicle):
    pass
class Car(venhicle):
    pass


p1 = Plane("BMWNEXUX","BMW","TYERS")
c1=Car("PAGANIX","PAGANI","LIGHT")

print(p1.Brand)