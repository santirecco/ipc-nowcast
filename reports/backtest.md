# Backtest del modelo

*Generado el 22/12/2026.*

Se simula el pronóstico de cada mes usando solo la información disponible en ese momento:
- **Inicio de mes:** solo la proyección estadística por región y división.
- **Mitad de mes:** además, los precios hasta el día 15: góndolas de todo el país (SEPA, desde septiembre de 2024),
  verduras y frutas mayoristas (Mercado Central, desde 2026), hacienda (desde 2017) y combustibles (precio de YPF;
  a mitad de mes solo el cambio del mes anterior). Cada clase usa solo las fuentes que la mejoraron fuera de muestra
  (ver reports/adelantados.md). En todos los momentos, las prepagas siguen su regla de ajuste (IPC de dos meses antes).
- **Día 22:** lo mismo con los precios hasta el día 22 (calibración propia; se usa desde el día 22 hasta fin de mes).
- **Fin de mes:** lo mismo con el mes completo.
- **Víspera:** además, el IPC de la Ciudad de Buenos Aires del mismo mes, que se publica unos días antes que INDEC
  Con 12 meses de historia o más, se usa por rubro: cada división del GBA se corrige hacia la misma división de la
  Ciudad, var = modelo + k × (Ciudad − modelo), con k estimado con los meses anteriores. Antes de eso, se mezcla el
  nivel general (peso estimado con la historia). En los meses en que la Ciudad
  se desvió de INDEC con el mismo signo todos los años (enero y julio) se corrige el IPC CABA por ese desvío típico.

El calendario de regulados y los supermercados online no tienen historia: su aporte se mide en la prueba en
paralelo de los próximos meses. Los meses sin datos de SEPA (abril a junio de 2026) solo usan la hacienda.

## Error contra el dato de INDEC (nacional, variación mensual)

| Período | Momento | Error promedio (pp) | 80% de los meses dentro de (pp) | Error máximo (pp) | Meses |
|---|---|---|---|---|---|
| jul-24 en adelante | Inicio de mes (solo estadística) | 0,40 | ±0,67 | 1,24 | 29 |
| jul-24 en adelante | Mitad de mes (+ precios hasta el día 15) | 0,34 | ±0,60 | 1,05 | 29 |
| jul-24 en adelante | Día 22 (+ precios hasta el día 22) | 0,32 | ±0,57 | 1,05 | 29 |
| jul-24 en adelante | Fin de mes (+ precios del mes completo) | 0,34 | ±0,65 | 1,12 | 29 |
| jul-24 en adelante | IPC CABA solo | 0,35 | ±0,57 | 1,07 | 29 |
| jul-24 en adelante | Víspera (modelo + IPC CABA) | 0,30 | ±0,55 | 0,92 | 29 |
| 2025-2026 | Inicio de mes (solo estadística) | 0,35 | ±0,45 | 1,24 | 23 |
| 2025-2026 | Mitad de mes (+ precios hasta el día 15) | 0,29 | ±0,55 | 1,05 | 23 |
| 2025-2026 | Día 22 (+ precios hasta el día 22) | 0,27 | ±0,48 | 1,05 | 23 |
| 2025-2026 | Fin de mes (+ precios del mes completo) | 0,28 | ±0,49 | 1,12 | 23 |
| 2025-2026 | IPC CABA solo | 0,29 | ±0,50 | 0,93 | 23 |
| 2025-2026 | Víspera (modelo + IPC CABA) | 0,22 | ±0,41 | 0,88 | 23 |
| últimos 16 meses | Inicio de mes (solo estadística) | 0,24 | ±0,30 | 0,46 | 17 |
| últimos 16 meses | Mitad de mes (+ precios hasta el día 15) | 0,20 | ±0,33 | 0,63 | 17 |
| últimos 16 meses | Día 22 (+ precios hasta el día 22) | 0,17 | ±0,31 | 0,51 | 17 |
| últimos 16 meses | Fin de mes (+ precios del mes completo) | 0,16 | ±0,30 | 0,50 | 17 |
| últimos 16 meses | IPC CABA solo | 0,22 | ±0,30 | 0,82 | 17 |
| últimos 16 meses | Víspera (modelo + IPC CABA) | 0,15 | ±0,18 | 0,43 | 17 |

## Detalle mes a mes

| Mes | INDEC | Inicio de mes | Mitad de mes | Día 22 | Fin de mes | IPC CABA | Víspera | Clases con datos propios |
|---|---|---|---|---|---|---|---|---|
| 11/2026 | 1,5 | 1,74 | 1,63 | 1,55 | 1,44 | 1,62 | 1,35 | 174 |
| 10/2026 | 2,2 | 1,94 | 1,95 | 2,03 | 2,11 | 1,92 | 2,04 | 174 |
| 09/2026 | 1,9 | 1,82 | 1,90 | 1,97 | 2,00 | 1,84 | 1,95 | 174 |
| 08/2026 | 1,7 | 1,89 | 1,66 | 1,72 | 1,76 | 1,69 | 1,71 | 174 |
| 07/2026 | 2,1 | 1,85 | 2,01 | 2,01 | 2,16 | 2,93 | 2,22 | 180 |
| 06/2026 | 1,9 | 2,33 | 2,28 | 2,28 | 2,29 | 1,81 | 2,07 | 180 |
| 05/2026 | 2,1 | 2,61 | 2,03 | 2,03 | 2,31 | 2,11 | 2,28 | 180 |
| 04/2026 | 2,6 | 2,35 | 2,49 | 2,49 | 2,66 | 2,48 | 2,59 | 180 |
| 03/2026 | 3,4 | 3,14 | 2,75 | 2,94 | 2,91 | 3,00 | 2,97 | 180 |
| 02/2026 | 2,9 | 2,59 | 2,38 | 2,39 | 2,40 | 2,60 | 2,46 | 180 |
| 01/2026 | 2,9 | 2,60 | 2,74 | 2,83 | 2,87 | 3,06 | 3,07 | 180 |
| 12/2025 | 2,8 | 2,52 | 2,91 | 2,82 | 2,85 | 2,66 | 2,74 | 180 |
| 11/2025 | 2,5 | 2,39 | 2,56 | 2,59 | 2,63 | 2,41 | 2,49 | 180 |
| 10/2025 | 2,3 | 2,07 | 2,16 | 2,19 | 2,28 | 2,16 | 2,23 | 180 |
| 09/2025 | 2,1 | 1,98 | 1,99 | 2,04 | 2,19 | 2,21 | 2,12 | 180 |
| 08/2025 | 1,9 | 1,67 | 1,53 | 1,55 | 1,54 | 1,59 | 1,46 | 180 |
| 07/2025 | 1,9 | 1,85 | 1,66 | 1,68 | 1,77 | 2,49 | 1,86 | 180 |
| 06/2025 | 1,6 | 1,84 | 1,63 | 1,63 | 1,70 | 2,15 | 2,01 | 180 |
| 05/2025 | 1,5 | 2,74 | 2,55 | 2,55 | 2,62 | 1,57 | 1,88 | 180 |
| 04/2025 | 2,8 | 3,46 | 3,49 | 3,49 | 3,48 | 2,32 | 2,67 | 180 |
| 03/2025 | 3,7 | 2,79 | 2,92 | 2,92 | 2,95 | 3,17 | 3,10 | 180 |
| 02/2025 | 2,4 | 2,27 | 2,63 | 2,63 | 2,63 | 2,06 | 2,23 | 180 |
| 01/2025 | 2,2 | 2,88 | 2,79 | 2,79 | 2,97 | 3,14 | 3,09 | 174 |
| 12/2024 | 2,7 | 2,61 | 3,08 | 3,08 | 3,06 | 3,33 | 3,25 | 174 |
| 11/2024 | 2,4 | 3,15 | 3,07 | 3,07 | 3,20 | 3,17 | 3,18 | 168 |
| 10/2024 | 2,7 | 3,84 | 3,47 | 3,47 | 3,49 | 3,24 | 3,31 | 162 |
| 09/2024 | 3,5 | 4,49 | 4,04 | 4,04 | 4,09 | 4,01 | 4,03 | 168 |
| 08/2024 | 4,2 | 4,15 | 3,87 | 3,97 | 4,01 | 4,18 | 4,13 | 168 |
| 07/2024 | 4,0 | 4,62 | 4,54 | 4,54 | 4,61 | 5,10 | 4,95 | 168 |
