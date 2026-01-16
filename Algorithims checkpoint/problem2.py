def dot_product(v1, v2):
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps

def check_orthogonal(v1, v2):
    ps = dot_product(v1, v2)
    if ps == 0:
        print("Vectors are Orthogonal")
    else:
        print("Vectors are NOT Orthogonal")

v1 = [1, 2, 3]
v2 = [-6, 3, 0]

check_orthogonal(v1, v2)
