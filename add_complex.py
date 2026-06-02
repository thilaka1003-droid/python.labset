class complex:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag

    def __add__(self,other):
        real_part=self.real+other.real
        imag_part=self.imag+other.imag
        return complex(real_part,imag_part)

    def display(self):
        print(self.real,"+","i",self.imag)
            
c1=complex(2,3)
c2=complex(3,4)

c3= c1 + c2

print("First complex number")
c1.display()
print("second complex number")
c2.display()
print("sum complex number")
c3.display()






        