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

