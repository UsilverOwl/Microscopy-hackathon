# Notas de la fase 0: entorno y verificación (2026-12-15)

## Qué se hizo
1. **Estructura y git**: ya existían del commit inicial (`56d1a37`): carpetas de `CLAUDE.md`, `.gitignore` (excluye `data/raw/*`, `data/processed/*`, `sims/`, resultados pesados, PDF y secretos). Se añade `scripts/` para los guiones reproducibles de cada fase.
2. **Entorno** con micromamba (no hay `conda`): `micromamba create -y -f environment.yml` crea el entorno `afm`. Se fija `ppafm==0.4.1` en `environment.yml`. El bloqueo exacto de los paquetes conda está en `environment.lock.txt` (`micromamba env export --explicit`). Los paquetes pip no entran en ese bloqueo: ppafm 0.4.1, pydantic 2.14.4, toml 0.10.2.
3. **Prueba de ppafm** con el ejemplo oficial `examples/PTCDA_single` de la etiqueta v0.4.1 en GitHub, en CPU → `results/figures/fase0_ppafm_test.png`.
4. **Bibliografía**: las 7 referencias [C] se verificaron contra Crossref y arXiv y pasaron a [V]. Se descargaron los PDF de acceso abierto.

## Sistema
- Arch Linux, kernel 7.3.8. CPU de 24 hilos, **13 GB de RAM** (unos 2 GB libres en el momento de la prueba) y 329 GB libres en disco.
- GPU integrada AMD Radeon 890M. OpenCL disponible con **rusticl** (Mesa), que avisa de que la libclc no está parcheada. Hay también una plataforma **Xilinx XRT** que falla al consultarla (`clGetDeviceInfo: OUT_OF_HOST_MEMORY`).

## Versiones (entorno `afm`)
Python 3.11.18 · numpy 2.4.6 · scipy 1.17.1 · pandas 3.1.2 · matplotlib 3.11.2 · scikit-image 0.26.0 · PyYAML 6.0.5 · RDKit 2026.09.3 · ASE 3.30.0 · pyopencl 2026.1.5 · ppafm 0.4.1 · pytest 9.2.0 · xtb 6.8.0 (103e542).

## Resultados
- Observado: `import ppafm, rdkit, ase` funciona. `xtb --version` responde 6.8.0. RDKit genera un confórmero 3D de fenol (semilla 42).
- Observado: el ejemplo PTCDA (malla 200³ del campo de fuerzas, klat 0,5 N/m, Q −0,10 e, A 0,5 y 2,0 Å) tarda **unos 22 s en CPU** (los pasos de campo de fuerzas y relajación corren con OpenMP).
- Observado: Δf simulado entre −0,22 y +0,39 Hz con A = 2,0 Å, 36 alturas. La orientación de la figura coincide con la `df_atoms_000.png` que genera ppafm con los átomos superpuestos.
- Observado: `ppafm.ocl.oclUtils.init_env(i_platform=0)` arranca en rusticl. **No se ha ejecutado todavía ningún kernel de simulación en GPU**; queda para la fase 3 si la CPU se queda corta.
- Observado (trampa de la API): en ppafm 0.4.1, `io.load_scal_field` devuelve el array como **(nx, ny, nz)**, aunque el docstring dice (nz, ny, nx). El script de la figura lo transpone. Habrá que tenerlo en cuenta en `simulate.py`.
- Observado: en la figura oficial, la altura del corte 0 es `Tip_z = 17,50 Å`, mientras que el eje z de la rejilla `df.xsf` empieza en 13,5 Å. Interpretación: la diferencia de 4 Å coincide con `r0Probe = 4 Å` (longitud punta–partícula sonda), pero no lo he comprobado en el código. Antes de comparar alturas con el experimento en la fase 3 hay que fijar qué z se usa.

Reproducir: `micromamba run -n afm bash scripts/fase0_ppafm_test.sh` (descarga el ejemplo a `sims/fase0_ptcda/`, que no se versiona).

## Bibliografía
| Ref. | Resultado |
|---|---|
| Schuler et al. 2015 JACS | DOI correcto; se añade 137, 9870-9876 |
| Hapala et al. 2014 PRB | correcto (90, 085421) |
| Gross et al. 2009 Science | correcto (325, 1110-1114) |
| Gross et al. 2012 Science | correcto; páginas 1326-1329; hay 9 autores |
| Sader & Jarvis 2004 APL | correcto (84, 1801-1803) |
| Guo et al. 2017 (arXiv:1706.04599) | correcto (Guo, Pleiss, Sun, Weinberger) |
| ASD-STM 2024 | autores verificados: Kurki, Oinonen, Foster; *ACS Nano* 18, 11130-11138 |
| Schulz et al. 2018 (marcada [V]) | **la descripción no coincidía con el título**. El título real es "Elemental Identification by Combining AFM and KPFM", y se ha corregido |
| PSJ 2026 | se añade 7:213 (31 pp) |

PDF en `reference/papers/` (no versionados por derechos de autor): PSJ 2026, Hapala 2014 (arXiv), Hapala 2016, Zahl 2019 (OSTI), ppafm 2024 (repositorio Empa), Alldritt 2020 (arXiv), Oinonen 2022 ACS Nano (arXiv), ASD-STM (arXiv), QUAM-AFM (idUS), cGAN 2023, Järvi 2021 (**preprint de Research Square, no la versión publicada**), Guo 2017, arXiv:2509.02240. Varios son preprints; para citar páginas o figuras concretas hay que contrastarlos con la versión publicada.
No se pudieron descargar automáticamente, aunque son de acceso abierto: Kaiser 2022 (Wiley), Oinonen 2022 MRS Bull. (Springer) y Schulz 2018 (PMC6097802). Los servidores devolvieron HTML en lugar del PDF. Se pueden bajar desde el navegador. Las 4 [C] de pago (Schuler 2015, Gross 2009 y 2012, Sader 2004) no se descargaron.

## Problemas y dudas abiertas
- **RAM de 13 GB**: una malla de 200³ por componente y campo cabe, pero muchos candidatos × parámetros de punta en paralelo pueden agotarla. En la fase 3 conviene medir el pico de memoria y limitar los procesos paralelos.
- rusticl con libclc sin parchear: puede dar resultados erróneos en GPU. Si se usa la GPU, hay que comparar primero GPU y CPU en un caso conocido.
- Para que pyopencl no elija la plataforma Xilinx, usar `PYOPENCL_CTX=0` o `init_env(i_platform=0)`.

## Decisiones para Peter
1. ¿Basta con la CPU (unos 20 a 40 s por candidato y punta con el modelo puntual) o quieres que en la fase 3 se valide también la vía GPU?
2. Los 3 PDF que no se descargaron, si te interesan, bájalos a mano a `reference/papers/`.
3. Dataset: la fase 1 intentará la descarga desde Nextcloud. Si prefieres bajarlo tú, ponlo en `data/raw/`.

## Coste
No conozco el coste exacto de la sesión; consúltalo con `/cost`. Sin corridas caras: la única simulación fue el ejemplo PTCDA.
