import numpy as np

# lista_array=np.array([1, 2, 3, 4, 5]) #criando array dimensional
# print(lista_array[0]) #identificando cada elemnto da lista
# print(type(lista_array))

# criando matriz numpy inteira de 2 dimensoes

# two_dimensional_list=[[0, 1, 2], [3, 4, 5], [6, 7, 8]]

# print(two_dimensional_list)
# print(type(two_dimensional_list))

# numero_list=np.array(two_dimensional_list)
# print(type(numero_list))

# Criando matrizes numpy flutuantes

# python_list=[1,2,3,4,5]

# num_array_list2=np.array(python_list, dtype=float) # usamos o argumento dtype e atribuimos float para gerar lista de valores flutuantes
# print(num_array_list2)

# Criando matrizes numpy booleanas

# num_boll_array=np.array([0, 1, -1, 0, 0], dtype=bool)
# print(num_boll_array)

# Criando matriz multidimensional usando numpy

# two_dim_list=[[0,1,2], [3,4,5], [6,7,8]]
# num_dim_list=np.array(two_dim_list)
# print(num_dim_list)
# num_from=np.array([0,1,2,3,4,5])
# two_dim_list= np.array([[0,1,2], [3,4,5], [6,7,8]])

# np_list=num_from.tolist()

# my_list=two_dim_list.flatten().tolist() #o metodo flatten() transforma em linaear
# print(np_list)
# print('two dimension ', my_list)

# Criando matriz numpy a partir da tupla

# minha_tupla=(1,2,3,4,5)
# meu_array=np.array(minha_tupla)
# print(meu_array)

# Forma da matriz numpy com metodo shape

# nums=np.array([1,2,3,4,5])
# print(nums.shape)

# list_arr=np.array([[0,1,2,3],
#                    [4,5,6,7],
#                    [8,9,10,11], [12,13,14,15], [16,17,18,19]])

# print(list_arr.shape)

#tipos de dados na matriz Numpy

int_lists = [-3, -2, -1, 0, 1, 2,3]
int_array = np.array(int_lists)
float_array = np.array(int_lists, dtype=float)

print(int_array)
print(int_array.dtype)
print(float_array)
print(float_array.dtype)