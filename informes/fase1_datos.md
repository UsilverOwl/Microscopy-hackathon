# Fase 1: qué hay en los datos

**Los datos sirven para el reto: hay pilas de imágenes a 12–26 alturas para nueve moléculas, con corriente túnel alineada. Faltan dos números del instrumento y no hay ninguna molécula de estructura conocida para validar.**

## Lo que encontramos
- 13 carpetas, 337 barridos, 2042 imágenes. Todas se leen sin error.
- Cada imagen es un mosaico: una ventana recién medida rodeada de restos de barridos anteriores. Sabemos separar la ventana de forma objetiva (donde el canal de altura coincide con la consigna). Quedan 219 barridos limpios.
- Las carpetas no siguen la numeración del artículo. Seis quedaron identificadas con seguridad gracias a las alturas impresas en las figuras suplementarias: M1 es la molécula 13, M4 la 4, M7 la 2, M3 la 1, M0 la 5 y M5 (con menos seguridad) la 6.

## Lo que falta
- La amplitud de oscilación del sensor en ångström. Sin ella, la simulación no fija la escala en Hz.
- La escala de la corriente túnel: la unidad escrita en los archivos no cuadra con los valores.
- Una molécula de estructura cierta. El artículo llama "potenciales" a todas sus estructuras.

## Moléculas que propongo atacar
1. M4 (molécula 4 del artículo): dos grupos laterales que el artículo duda entre metilo y amina. 15 alturas.
2. M1 (molécula 13): tres grupos sin resolver. La mejor pila, 21 alturas.
3. M5 (molécula 6): sin grupos pendientes. Sirve de control.

## Lo que tienes que decidir
1. Cómo validamos el simulador sin moléculas conocidas.
2. Si escribimos a Percy Zahl para pedir la amplitud y la escala de corriente.
3. Si apruebas las tres moléculas.

Figuras: `results/figures/galeria/` (empieza por `hoja_contacto_df.png` y `M1_df_pila.png`). Detalle: `NOTAS_FASE_1.md`.
