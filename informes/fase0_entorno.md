# Fase 0: preparar el terreno

**En resumen:** las herramientas están instaladas y funcionan. El simulador de AFM (ppafm) reproduce su ejemplo oficial en unos 20 segundos en el portátil. Las 7 referencias que estaban sin comprobar eran correctas y una descripción mal puesta quedó corregida.

## Qué se hizo
1. Se creó un entorno de Python aislado llamado `afm`, con todo lo necesario: RDKit para la química, ASE para las geometrías, xtb para relajar moléculas y ppafm para simular imágenes AFM.
2. Se simuló la molécula de ejemplo de ppafm (PTCDA) para comprobar que el simulador funciona.
3. Se verificaron las referencias contra Crossref y arXiv y se descargaron los PDF de acceso abierto.

## Qué encontramos
- Todo funciona en CPU. La GPU del portátil se detecta, pero no se ha probado simulando.
- Trampa a recordar: ppafm guarda las imágenes con los ejes en un orden distinto al que dice su documentación. Ya está corregido en nuestro código.
- El portátil tiene solo 13 GB de RAM. Para muchas simulaciones conviene usar el servidor (ver [computo_servidor-calculo.md](computo_servidor-calculo.md)).

![Prueba de ppafm](../results/figures/fase0_ppafm_test.png)

## Qué no sabemos todavía
- Qué referencia de altura usa ppafm frente a la del microscopio. Se resuelve en la fase 3.

Detalle técnico: `NOTAS_FASE_0.md`.
