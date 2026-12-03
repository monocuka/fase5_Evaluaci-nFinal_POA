# Control de inventario – Beauty by Eli Osorio

## Fase 5 – Evaluación Final POA

**Universidad:** Universidad Nacional Abierta y a Distancia – UNAD  
**Programa:** Ingeniería Multimedia  
**Curso:** Fundamentos de Programación (213022)  
**Grupo:** 213022A_2204  
**Estudiante:** Jasmin Eliana Osorio Osorio  
**Tutor:** Víctor Hugo Ruiz Calvo

## Descripción del proyecto

Este proyecto corresponde al problema 3 del Anexo 4 de la Fase 5 del curso Fundamentos de Programación.

Para desarrollarlo tomé como ejemplo mi emprendimiento Beauty by Eli Osorio, utilizando cinco productos de la marca Küül y cantidades simuladas con fines académicos.

El programa está desarrollado en Python y permite identificar qué productos necesitan reabastecimiento y cuántas unidades se deben comprar para alcanzar el inventario mínimo establecido.

## Productos utilizados

| Código | Producto | Stock actual | Stock mínimo |
|---|---|---:|---:|
| B001 | Champú Rescue Me Küül | 3 | 8 |
| B002 | Mascarilla Cure Me Küül | 2 | 5 |
| B003 | Peróxido Küül de 20 volúmenes | 6 | 4 |
| B004 | Tintes Küül | 4 | 10 |
| B005 | Tratamiento Rescue Me Küül | 1 | 5 |

## Funcionamiento del programa

El programa utiliza una matriz para almacenar los productos y sus cantidades.

Se implementaron tres funciones principales:

- `calcular_cantidad_a_pedir()`: calcula las unidades que se necesitan comprar.
- `mostrar_reabastecimiento()`: recorre la matriz mediante un ciclo `for` y muestra los resultados.
- `probar_calculos()`: realiza cuatro pruebas para comprobar el funcionamiento del cálculo.

Cuando las existencias son menores al mínimo requerido, el programa calcula la diferencia. Si son iguales o mayores, indica que no se necesitan comprar unidades.

## Pruebas realizadas

El programa fue ejecutado en Visual Studio Code y se comprobaron cuatro situaciones:

1. Stock por debajo del mínimo.
2. Stock igual al mínimo.
3. Stock por encima del mínimo.
4. Producto sin existencias.

Las cuatro pruebas finalizaron correctamente.

## Cómo ejecutar el programa

Se necesita tener Python 3 instalado.

Desde la terminal, dentro de la carpeta del proyecto, ejecutar:

```bash
python3 Problema3_Inventario_Beauty_Fase5.py
```

## Tecnologías utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub

## Conclusión

Este ejercicio me permitió aplicar los conocimientos adquiridos durante el curso sobre matrices, funciones, condicionales y ciclos repetitivos.

Además, pude relacionar la programación con una necesidad de mi emprendimiento, desarrollando una solución básica que puede servir como punto de partida para mejorar el control de inventarios de Beauty by Eli Osorio.

---

Proyecto académico desarrollado para la UNAD – Diciembre de 2026.
