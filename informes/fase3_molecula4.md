# Molécula 4: qué se puede decir y qué no

*16-12-2026, revisado a las 05:35 tras la auditoría. Resumen para Peter de las tareas de la noche. Detalle en `NOTAS_FASE_2.md`; figuras y tablas en `notebooks/02_metodo_y_resultados_M4.ipynb`.*

**El flujo completo funciona y es reproducible, pero con los datos y el simulador actuales no permite decir qué grupo hay en el sitio estudiado de la molécula 4. Lo que entrega es el método y la medida de sus límites.**

## Lo que se hizo
Se tomó la estructura que el artículo propone para la molécula 4 y se generaron diez variantes que solo cambian el grupo de un sitio (el del anillo bencénico del extremo): H, CH3, C2H5, NH2, OH, SH, CHO, COOH, OCH3 y CN. Cada una se simuló como imagen de AFM y se comparó con la imagen medida.

## Lo que salió
1. **El simulador es coherente consigo mismo en moléculas planas.** En imágenes simuladas de coroneno y perileno, el detector de anillos recupera todos los anillos, mejor con una punta más rígida de la que veníamos usando (0,5 en lugar de 0,25 N/m). No se ha comparado con imágenes medidas de esas moléculas.
2. **La imagen real no distingue con claridad la estructura del artículo de otras moléculas.** Queda por encima de 17 de 18 moléculas señuelo, pero la ventaja no se separa de cero y cambia con un dato del instrumento que no tenemos: con la amplitud más baja probada baja al tercer puesto, o al séptimo según la medida.
3. **En simulación contra simulación, el grupo se acierta a medias.** Con otra punta: 82 % (intervalo 60–98) con punta cargada, y un grupo, el formilo, no se reconoce nunca. Con otra conformación de la molécula: 64 % (37–87), que baja al 49 % si se cuentan solo los grupos cuya conformación cambió de verdad; ahí las probabilidades dejan de ser fiables. El azar sería un 10 %.
4. **En la imagen real, los tres grupos más pequeños empatan.** H, NH2 y OH puntúan igual en todas las combinaciones probadas. No se puede decir cuál es, ni si hay sustituyente.
5. **Hay una tendencia, no una exclusión:** metilo, metoxilo y carboxilo quedan siempre algo por debajo de esos tres. Un etilo que apunte hacia la punta encaja bastante peor, pero solo se probó una orientación y depende de qué cara de la molécula mire hacia arriba, que no está determinado.

## Por qué no se llega más lejos
- No conocemos la amplitud de oscilación. El orden de los candidatos cambia con ella.
- En otras pilas del mismo conjunto la punta deriva de lado y en altura durante las horas de medida; en la de la molécula 4 no hay con qué medirlo.
- La molécula tiene un carbono quiral y varias conformaciones; cuál está sobre la superficie no se sabe.
- El simulador es el nivel más sencillo: sin sustrato de cobre y con la punta sin carga.

## Actualización del 16-12 por la mañana: las curvas puntuales
Además de las imágenes, el dataset trae curvas de Δf frente a la altura medidas en un punto. Se tarda un minuto en medir cada una, así que no arrastran la deriva de horas de las pilas. Se usaron las 7 que caen sobre la molécula 4.

1. **El simulador no reproduce esas curvas.** Acierta en la zona de repulsión, pero la atracción que simula es entre 3,5 y 3,9 veces menor que la medida a 2–4 Å de distancia. El desajuste (3,1 Hz) supera el límite que se había fijado de antemano (2,75 Hz), y la amplitud de oscilación sigue sin poder deducirse de los datos. No sé todavía la causa: puede ser la atracción del cuerpo de la punta, que el simulador no incluye, o un dato del sensor que no tenemos.
2. **Consecuencia:** no se repiten las comparaciones con imágenes «con la amplitud calibrada», porque no hay tal amplitud. Lo dicho arriba sobre el sitio no cambia.
3. **Un indicio a favor de la estructura del artículo, débil.** La altura a la que la punta «nota» la molécula en cada uno de los 7 puntos sigue la altura que predice la densidad electrónica del cálculo DFT (correlación 0,93 en una de las dos orientaciones de la molécula; 0,30 en la otra). Pero casi todo el acuerdo viene de un solo punto alto, y no se ha probado si otra molécula parecida daría lo mismo. No vale como validación.
4. **Figura del laplaciano** de la densidad en el sitio para H, NH2, OH y SH (`results/figures/p9_laplaciano_sitio.png`): explica dónde cabría esperar diferencias entre grupos; la punta no mide esa magnitud.

## Errores encontrados y corregidos esta noche
Las revisiones independientes detectaron fallos que habrían llevado a conclusiones falsas: una restricción de giro que penalizaba a la molécula del artículo; una lectura equivocada de las alturas; una prueba sintética que parecía perfecta porque comparaba una simulación consigo misma; variantes que habían quedado en enantiómeros distintos sin que nadie lo decidiera; y una comparación con la imagen real en la que la altura se había ajustado solo para uno de los candidatos. Están corregidos y explicados en las notas. Varias afirmaciones de la primera versión de este informe iban más lejos de lo que permiten los datos y se han rebajado.

## Qué tienes que decidir
1. ~~Enviar el mensaje a Percy Zahl.~~ Enviado el 16-12. Si responde, conviene preguntarle también la rigidez del sensor.
2. **La quiralidad:** ¿el dibujo del artículo pretende una configuración concreta en el CH del anillo saturado? Las plantillas deberían incluir las dos manos.
3. **Qué presentar el jueves.** Mi propuesta: el flujo reproducible, la prueba sintética con su matriz de confusión como medida de confianza, y el resultado sobre la molécula 4 tal como es: sin asignación, con una tendencia débil a favor de los grupos pequeños.
4. Los ajustes anotados en `informes/COLA_NOCHE.md`, sección «Ajustes propuestos».
