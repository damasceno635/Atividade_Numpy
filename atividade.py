import numpy as np

# 1. Array 1D de 0 a 9
arr = np.arange(10)
print("1)")
print("Array:", arr)
print("Shape:", arr.shape)
print("Dtype:", arr.dtype)
print("Ndim:", arr.ndim)
print("Tamanho:", arr.size)
print("-" * 50)


# 2. Acessos
a = np.array([10, 20, 30, 40, 50])
print("2)")
print("Primeiro elemento:", a[0])
print("Último elemento:", a[-1])
print("Três primeiros:", a[:3])
print("-" * 50)


# 3. Matriz 3x3
mat = np.arange(1, 10).reshape(3, 3)
print("3)")
print("Matriz:\n", mat)
print("Segunda linha:", mat[1])
print("Terceira coluna:", mat[:, 2])
print("Elemento central:", mat[1, 1])
print("-" * 50)


# 4. Operações entre arrays
A = np.array([1, 2, 3])
B = np.array([4, 5, 6])
print("4)")
print("Soma:", A + B)
print("Multiplicação elemento a elemento:", A * B)
print("Produto escalar:", np.dot(A, B))
print("-" * 50)


# 5. Broadcasting
mat = np.ones((3, 3))
vetor = np.array([1, 2, 3])
resultado = mat + vetor
print("5)")
print("Resultado:\n", resultado)
print("Explicação: o vetor é somado a cada linha da matriz automaticamente (broadcasting).")
print("-" * 50)


# 6. Filtro e substituição
arr = np.random.rand(10)
print("6)")
print("Array original:", arr)

maiores = arr[arr > 0.5]
print("Valores > 0.5:", maiores)

arr[arr < 0.2] = 0
print("Substituir valores < 0.2 por 0:", arr)
print("-" * 50)


# 7. Estatísticas
arr = np.random.rand(5, 5)
print("7)")
print("Array:\n", arr)
print("Média geral:", arr.mean())
print("Média por linha:", arr.mean(axis=1))
print("Máximo por coluna:", arr.max(axis=0))
print("-" * 50)


# 8. Reshape
arr = np.arange(12)
print("8)")
print("Original:", arr)

mat_3x4 = arr.reshape(3, 4)
print("3x4:\n", mat_3x4)

mat_2x2x3 = arr.reshape(2, 2, 3)
print("2x2x3:\n", mat_2x2x3)

volta = arr.reshape(-1)
print("Voltando para 1D:", volta)
print("-" * 50)


# 9. Matrizes 2x2
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("9)")
print("Produto matricial:\n", np.dot(A, B))

det = np.linalg.det(A)
print("Determinante de A:", det)

if det != 0:
    inv = np.linalg.inv(A)
    print("Inversa de A:\n", inv)
else:
    print("A matriz não possui inversa")
print("-" * 50)


# 10. Notas dos alunos
np.random.seed(0)  # Para reprodutibilidade
notas = np.random.uniform(0, 10, (10, 3))

print("10)")
print("Notas:\n", notas)

media_aluno = notas.mean(axis=1)
print("Média por aluno:", media_aluno)

media_prova = notas.mean(axis=0)
print("Média da turma por prova:", media_prova)

aprovados = media_aluno >= 7
print("Alunos aprovados (True = aprovado):", aprovados)