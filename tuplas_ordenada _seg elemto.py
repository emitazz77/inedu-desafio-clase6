#ordena las tuplas por el segundo elemento


#sorted = iterable en orden ascendente
#key = argumento nombrado o parametro nombrado 
#lista de tuplas basada en gr de elementos de bizcochuelos

print('Los siguientes elementos son para receta un bizcochuelo en grs')
bizcochuelo= [('azucar',20,'gr'),('Polvo Hornear',5,'gr'),('Harina',150,'gr'),('mezcla exquisita',200,'gr')]

#el valor de la tupla es '1' porque es x el segundo elemento en este caso la tupla el seg elemto es 1
#ya que las tuplas como las listas arracan en 0
ingredientes_ordenados_gramos= sorted(bizcochuelo, key=lambda tupla: tupla[1])

print('Las acciones a realizar son las acciones a relizar a la mezcla, segun minutos')

acciones_a_realizar=[('Hornear',45, 'min'),('Batir',10, 'min'),('Airear',30,'min'),('Decorar',25,'min')]

#tambien se puede ordenar la tupla en '-1' pero solo si fueran dos elementos (mostraria el ultimo , x eso -1)
#en este caso son 3 elementos (seria tercer elemento=2... no se puede usar el '-1' iria al tercer elemento
#buscamos sea ord por el segundo elemento o sea seg elemto=1
acciones_ordenadas= sorted(acciones_a_realizar,  key=lambda tupla: tupla[1])                               
print(ingredientes_ordenados_gramos)
print('!No olvidar!....Agregar:Dos huevos')
print(acciones_ordenadas)















