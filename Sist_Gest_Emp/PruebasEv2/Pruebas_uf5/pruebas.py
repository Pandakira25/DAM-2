#Cómo se define una función
def funcion_prueba():
    print('hola')

#cuando le pongo un igual a un parámetro es un parámetro por omisión
#por ende no es obligatorio que lo pasen
def segunda_funcion(param1, param2, param3=0):
    resultado = param1 + param2 - param3
    return resultado

def saludar(nombre, saludo = "Hola"):
    print(f"{saludo}, {nombre}")
    
def recorrer_parametros_arbitrarios(parametro_fijo, *parametros_arbitrarios):
    contador = 0
    for parametro in parametros_arbitrarios:
        contador += 1
        print(f"Parámetro arbitrario {contador}: {parametro}")


def recorrer_parametros_arbitrarios_clave(**parametros_arbitrarios_clave):    
    for clave, valor in parametros_arbitrarios_clave.items():
        print(f"parámetro arbitrario con clave {clave}: {valor}")


def multiplicar(param1, param2):
    resultado = param1 * param2
    return resultado

def calcular_importe_total(precio, descuento):
    importe_total = precio - (precio * descuento) / 100
    return importe_total


#No existe main pero lo podemos crear al principio del programa y llamarlo al final
def main():
    funcion_prueba()
    resultado3 = segunda_funcion(7,2,5)
    resultado2 = segunda_funcion(7,2)
    print(f"El resultado con tres parámetros es: {resultado3}")
    print(f"El resultado con dos parámetros es: {resultado2}")
    
    saludar("juan")
    saludar(saludo="Que tal?", nombre="Maria")  #puedo meter los parámetros desorganizados así
    
    recorrer_parametros_arbitrarios("fijo", "arb1", "arb2", "arb3")
    
    recorrer_parametros_arbitrarios_clave(clave1="pepe", clave2="pepita")
    
    datos = [35, 41]
    resultado = multiplicar(*datos)
    print(f"el resultado de multiplicar {datos[0]} y {datos[1]} es {resultado}")
    
    datos_clave = {"precio": 100, "descuento":20}
    importe = calcular_importe_total(**datos_clave)
    print(f"{datos_clave['descuento']} --- {datos_clave['precio']} --- {importe}")


if __name__ == "__main__":
    main()
