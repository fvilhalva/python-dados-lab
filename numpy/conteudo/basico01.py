import numpy as np

notas_lista = [8.5, 7.0, 9.2, 6.5]
notas_array = np.array(notas_lista)

print(notas_lista)
# [8.5, 7.0, 9.2, 6.5]

print(notas_array)
# [8.5 7.  9.2 6.5]

print(type(notas_lista))
# <class 'list'>

print(type(notas_array))
# <class 'numpy.ndarray'>

print(notas_array.dtype)
# float64 (todo elemento vira ponto flutuante de 64 bits)

print(notas_array.shape)
# (4,) (uma dimensão, com 4 elementos)

mistura = np.array([1, 2.5, 3])
print(mistura)
# [1.  2.5 3. ]

print(mistura.dtype)
# float64 (misturou int com float: o NumPy sobe tudo pro tipo mais abrangente)