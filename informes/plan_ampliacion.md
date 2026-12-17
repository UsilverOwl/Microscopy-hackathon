# Plan de ampliación (17-12, 11:30): otras moléculas y modelo de densidad completa

**Veredicto.** El modelo de densidad completa (FDBM) es viable y es lo que más podría mejorar la distinción N/O; cabe
hoy como prueba piloto en el sitio de M4 (≈ 5–6 h de reloj, casi todo desatendido). Extender el método del sitio a M1
también es viable (≈ 3–4 h). Cubrir **todo** el reto (las 14 moléculas de la Fig. 10) no es viable antes de la entrega.

## Lo que se comprobó para estimar (no supuesto)

| Prueba | Resultado |
|---|---|
| D1, mapa z* en el sitio de M4 (lanzado y terminado) | No distingue grupos: diferencias de 0,001–0,003 Å frente a 0,11 Å de dispersión molesta (`NOTAS_FASE_2.md`, D1) |
| Densidad electrónica DFT en malla con Multiwfn | 144 000 puntos en 1 s (4 hilos) → la malla completa de ppafm (14 M puntos) en ~2 min por variante |
| FDBM en el ppafm instalado (0.4.1) | Están todas las piezas: `ppafm-conv-rho` (Pauli por solapamiento de densidades), `ppafm-generate-dftd3` (vdW), `ppafm-generate-elff --tip_dens` (electrostática con la densidad de la punta) y `ppafm-relaxed-scan --noLJ` |
| Parámetros del FDBM | A = 12 y β = 1,2, con un desfase de −0,2 Å en z frente a DFT (ppafm 2024, *Comput. Phys. Commun.* 305, 109341, sección 2.2.4; en la bibliografía, [V]) |
| Pilas disponibles | M1, M4 y M5 (`data/processed/pilas`); las demás carpetas no tienen pila construida |

**Lo que falta comprobar antes de confiar en el FDBM:** cómo espera ppafm la densidad de la punta de CO (centrada en el
O, envuelta periódicamente, en e/Å³). Se resuelve con una prueba de 30–60 min: CO con ORCA, su densidad en la malla, y
una simulación de control en la que la repulsión debe aparecer sobre los átomos y no desplazada.

## Opción A — FDBM en el sitio de M4 (recomendada si hay tiempo hoy)

1. **Criterio previo:** el mismo de C2 (separación NH2–OH ≥ 2 en simulación; asignación en la pila real si un grupo
   supera a los demás por más de la sd entre cortes en las dos caras), más la validación (paso 3).
2. Densidad de la punta (CO) y prueba de convención (30–60 min).
3. **Validación con moléculas conocidas:** FDBM de H2Pc y TOAT (ya tienen DFT) y comparación átomo a átomo con lo
   medido, como en A9. Si el FDBM no mejora la correlación con la imagen, no se usa para M4 (≈ 1 h).
4. FDBM de H, NH2, OH y SH en el sitio de M4, dos caras, dos rigideces (≈ 1,5 h desatendido).
5. Análisis, revisión de código y notas (≈ 1 h).

Límite que no se resuelve: solo 4 grupos tienen DFT (CH3, CHO, COOH, OCH3, CN, C2H5 exigirían 6 cálculos ORCA más,
≈ 30–40 min cada uno).

## Opción B — Método del sitio en M1 (molécula 13 de la Fig. 10: «posible aldehído y tres grupos laterales sin resolver»)

1. Parametrizar `p2_variantes_sitio.py` y `p4_aplicacion_sitio.py` para otra molécula (hoy leen solo los bloques de
   M4) (≈ 1 h).
2. Variantes de los 10 grupos en un sitio de M1 + registro + puntuación (≈ 1,5 h desatendido).
3. Notas y diapositiva de apoyo (≈ 30 min).

Sin validación propia (B1/B3 no se repetirían para M1): el resultado se leería con los límites medidos en M4.

## Opción C — Todo el reto (14 moléculas)

No viable hoy: 11 moléculas no tienen pila construida, varias no tienen estructura extraída del artículo, y cada sitio
requiere su ronda de variantes, registro y validación (del orden de medio día por molécula).

## Qué decidir

- A, B, las dos o ninguna, sabiendo que la entrega es hoy y que el video y la revisión de las diapositivas van primero.
- Si se hace A, si se amplía a los 10 grupos (6 cálculos ORCA más).
