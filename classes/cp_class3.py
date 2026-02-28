# Object creation

class Triangle:
    def __init__(self, sides):
        self.sides = sides

    def perimeter(self):
        perimeter = 0
        for side in self.sides:
            perimeter += side
        return perimeter
    
my_triangle = Triangle( [3, 4, 5] )
print('first side', my_triangle.sides[0])
print('perimeter', my_triangle.perimeter())

# First Activity:

def minha_soma_vargs(*args):
    soma = 0
    for numero in args:
        soma += numero

    media = soma / len(args)

    return soma, media


if __name__ == "__main__":
    soma, media = minha_soma_vargs(10, 20, 30, 40)

    print("Soma:", soma)
    print("Média:", media)