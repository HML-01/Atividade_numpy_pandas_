# Ver a versão:
'''
import numpy as np
import pandas as pd
print(np.__version__)
print(pd.__version__)
'''

#Ideia:
'''
import numpy as np
 
notas = [7.5, 8.0, 6.5, 9.0, 7.0]
notas_array = np.array(notas)
#Mesma ideia --> int(input("..."))
 
print(type(notas))        # <class 'list'>   = Informação sobre o que aquilo é
print(type(notas_array))  # <class 'numpy.ndarray'>
print(notas_array)         # [7.5 8.  6.5 9.  7. ]
'''

#Exemplo diferente da ideia de listas, visto que, ele soma.
'''
import numpy as np 
notas = [7.5, 8.0, 6.5]
notas_array = np.array(notas)
print(notas array + 1)
'''

#Exemplos:
'''
import numpy as np

a=np.arange(11)
print(a)

b=np.arange(2, 10,2)
print (b)

c=np.arange(0, 1, 0.2)
print(c)
'''

#Exemplos:
'''
import numpy as np
# 5 números entre 0 e 1 (incluindo ambos)
d = np.linspace(0, 1, 5)
print(d)  # [0.   0.25 0.5  0.75 1.  ]
 
# 4 números entre 0 e 10
e = np.linspace(0, 10, 4)
print(e)  # [ 0.          3.33333333  6.66666667 10.

# Array de 5 zeros
z = np.zeros(5)
print(z)  # [0. 0. 0. 0. 0.]
 
# Array de 3 uns
u = np.ones(3)
print(u)  # [1. 1. 1.]
 
# Matriz 2x3 de zeros (2 linhas, 3 colunas)
m = np.zeros((2, 3))
print(m)
# [[0. 0. 0.]
#  [0. 0. 0.]]
'''

#Operações aritméticas:
'''
precos = np.array([29.90, 45.50, 12.00, 67.80])
# Aumentar todos os preços em 10%
novos_precos = precos * 1.10
print(novos_precos)  # [32.89 50.05 13.2  74.58]
 
# Desconto de R$ 5 em todos
com_desconto = precos - 5
print(com_desconto)  # [24.9  40.5   7.   62.8 ]

#Operações entre dois arrays
quantidades = np.array([2, 1, 5, 3])
precos = np.array([29.90, 45.50, 12.00, 67.80])
 
total_por_item = quantidades * precos
print(total_por_item)  # [ 59.8   45.5   60.   203.4 ]
print(total_por_item.sum())  # 368.7
'''

#Funções de agregação:
'''
dados = np.array([4, 7, 2, 9, 5, 1, 8])
 
print(dados.sum())    # 36   (soma total)
print(dados.mean())   # ~5.14 (média)
print(dados.min())    # 1    (menor valor)
print(dados.max())    # 9    (maior valor)
print(dados.std())    # ~2.67 (desvio padrão)
'''

#Broadcasting
'''
notas = np.array([6.0, 7.5, 8.0, 5.5])
# Somar 0.5 ponto extra para todos
# O valor 0.5 é "esticado" para [0.5, 0.5, 0.5, 0.5]
notas_ajustadas = notas + 0.5
print(notas_ajustadas)  # [6.5 8.  8.5 6. ]

•🎀-----------------------------------🎀-------------------------------------🎀•
'''


#Indexação booleana (filtro)
'''
import numpy as np
notas = np.array([5.0, 8.5, 3.0, 7.0, 9.5, 6.0])
 
# Quais notas são >= 7?
filtro = notas >= 7
print(filtro)  # [False  True False  True  True False]
 
# Usar o filtro para pegar só as notas aprovadas
aprovados = notas[filtro]
print(aprovados)  # [8.5 7.  9.5]
 
# Ou tudo em uma linha:
print(notas[notas >= 7])  # [8.5 7.  9.5]


•🎀-----------------------------------🎀-------------------------------------🎀•
'''

#Exercicios
#1
'''
import numpy as np #Importa a biblioteca numpy
a = np.arange(1, 11) #Cria um vetor de 1 a 10: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]
print(a) #Resultado impresso na tela: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]
print(a.shape) #Imprime o maior número : [10]
print(a[::2]) #Imprime a soma dos numeros de 2 em 2: [1, 3, 5, 7, 9] 
print(a[::-1]) # IMprime em ordem decescente: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(a.sum()) #Imprime o calculo da soma de todos termos: 55
print(a.mean()) #Imprime o calculo da média: 5.5
print(a[a > 5]) #Imprime os números maiores que 5: [6, 7, 8, 9, 10]
print(a[a % 3 == 0]) # Imprime os números multiplos de 3: [3, 6, 9]


•🎀-----------------------------------🎀-------------------------------------🎀•
'''
#2
'''
import numpy as np
notas=np.array([7.5, 6.0, 8.5, 7.0])
acimabimestre= notas[notas > notas.mean()]

print(notas.mean())
print(max(notas))
print(min(notas))
print(notas[notas > 7.25])
print('O aluno obteve cerca de', len(acimabimestre),'notas,acima da média')

resultado=np.round(notas, decimals=0, out=None)
print(resultado)

•🎀-----------------------------------🎀-------------------------------------🎀•
'''
#3
'''
import numpy as np
precos=np.array([19.90, 35.50, 42.00, 8.90, 120.00, 55.00])
print(precos-precos*0.15) 
print(precos[precos > 30])
print(precos.sum())

•🎀-----------------------------------🎀-------------------------------------🎀•
'''
#4
'''
import numpy as np
 
# Objetivo: criar um array de temperaturas e analisar
temperaturas = np.array([22, 25, 19, 30, "28", 21]) # Um dos termos está entre aspas, indicando assim um texto e não número como os demais.
 
media = temperaturas.sum() / len(temperaturas)
print("Média:", media)
 
acima_media = temperaturas[temperaturas > media]
print("Acima da média:", acima_media)
 
# Converter Celsius para Fahrenheit
fahrenheit = temperaturas * 9/5 + 32 # Deveria ter parênteses entre temperaturas e 9/5.
print("Em Fahrenheit:", fahrenheit)

•🎀-----------------------------------🎀-------------------------------------🎀•
'''

