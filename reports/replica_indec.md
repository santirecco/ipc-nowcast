# Réplica del IPC de INDEC

*Generado automáticamente el 15/12/2026 con datos hasta noviembre 2026.*

## Resultado

Con los pesos calibrados, el modelo reproduce **toda la serie oficial desde dic-2016** con error prácticamente nulo:
el nacional reconstruido desde las 72 celdas región × división difiere del publicado en
**0,0000%** como máximo en nivel, y en
**0** de
119 meses la variación mensual redondeada daría una décima distinta.

Control del último mes: variación nacional reconstruida **1,52%** vs publicada **1,5%**.

Hallazgos sobre cómo agrega INDEC:
- El IPC de cada región es un Laspeyres de sus 12 divisiones (también de Bienes/Servicios y de Estacional/Núcleo/Regulados).
- El nacional es un Laspeyres de los 6 niveles regionales: los pesos regionales **se mueven con los precios relativos**
  (no son fijos sobre las variaciones mensuales).
- Cada división nacional tiene sus propios pesos regionales, distintos del producto peso región × peso división.
- Los pesos publicados (1 decimal) difieren de los exactos en hasta 0,05 pp; por eso calibramos.

## Peso de cada división en el índice nacional

El peso efectivo es el que realmente pondera la variación del mes: el peso base ajustado por cuánto subió cada rubro
respecto del resto desde dic-2016.

| División | Peso dic-16 % | Peso nov-26 % | Cambio pp |
|---|---|---|---|
| Alimentos y bebidas no alcohólicas | 26,94 | 28,72 | 1,79 |
| Transporte | 10,99 | 11,56 | 0,57 |
| Restaurantes y hoteles | 8,99 | 10,94 | 1,95 |
| Vivienda, agua, electricidad, gas y otros combustibles | 9,41 | 10,91 | 1,49 |
| Salud | 8,01 | 9,02 | 1,00 |
| Recreación y cultura | 7,25 | 6,63 | -0,63 |
| Prendas de vestir y calzado | 9,89 | 6,56 | -3,33 |
| Equipamiento y mantenimiento del hogar | 6,36 | 5,02 | -1,34 |
| Bienes y servicios varios | 3,52 | 3,42 | -0,10 |
| Comunicación | 2,82 | 2,63 | -0,18 |
| Bebidas alcohólicas y tabaco | 3,48 | 2,37 | -1,12 |
| Educación | 2,32 | 2,21 | -0,10 |

## Peso de cada región en el índice nacional

| Región | Base calibrada % | Efectivo nov-26 % |
|---|---|---|
| GBA | 45,20 | 45,14 |
| Pampeana | 33,83 | 33,82 |
| Noreste | 4,52 | 4,53 |
| Noroeste | 6,80 | 6,83 |
| Cuyo | 5,14 | 5,18 |
| Patagonia | 4,51 | 4,50 |

## Peso de cada división dentro de su región (nov-26, %)

| División | GBA | Pampeana | Noreste | Noroeste | Cuyo | Patagonia |
|---|---|---|---|---|---|---|
| Alimentos y bebidas no alcohólicas | 25,23 | 30,69 | 37,18 | 35,74 | 30,44 | 27,92 |
| Bebidas alcohólicas y tabaco | 2,25 | 2,59 | 2,48 | 2,01 | 2,28 | 2,42 |
| Prendas de vestir y calzado | 5,85 | 6,85 | 6,95 | 7,74 | 7,05 | 8,64 |
| Vivienda, agua, electricidad, gas y otros combustibles | 11,07 | 9,85 | 13,05 | 10,60 | 11,68 | 14,61 |
| Equipamiento y mantenimiento del hogar | 4,96 | 5,06 | 5,71 | 4,71 | 4,89 | 5,35 |
| Salud | 9,48 | 9,61 | 6,14 | 7,27 | 8,71 | 5,78 |
| Transporte | 11,79 | 11,15 | 10,45 | 8,74 | 13,58 | 15,33 |
| Comunicación | 2,73 | 2,64 | 2,58 | 2,46 | 2,11 | 2,55 |
| Recreación y cultura | 7,00 | 6,85 | 5,19 | 5,18 | 5,61 | 6,10 |
| Educación | 3,01 | 1,36 | 1,25 | 2,41 | 1,76 | 1,89 |
| Restaurantes y hoteles | 13,06 | 9,98 | 5,87 | 10,02 | 8,41 | 6,26 |
| Bienes y servicios varios | 3,56 | 3,37 | 3,14 | 3,13 | 3,47 | 3,14 |

## Precisión de cada réplica

| Réplica | Error máx. en nivel (%) | Error máx. en variación mensual (pp) | Meses con otra décima |
|---|---|---|---|
| GBA: general desde divisiones | 0,0000 | 0,0000 | 0,0000 |
| GBA: general desde categorías | 0,0001 | 0,0001 | 0,0000 |
| Pampeana: general desde divisiones | 0,0001 | 0,0001 | 0,0000 |
| Pampeana: general desde categorías | 0,0001 | 0,0001 | 0,0000 |
| Noreste: general desde divisiones | 0,0000 | 0,0001 | 0,0000 |
| Noreste: general desde categorías | 0,0001 | 0,0001 | 0,0000 |
| Noroeste: general desde divisiones | 0,0000 | 0,0001 | 0,0000 |
| Noroeste: general desde categorías | 0,0001 | 0,0001 | 0,0000 |
| Cuyo: general desde divisiones | 0,0001 | 0,0001 | 0,0000 |
| Cuyo: general desde categorías | 0,0001 | 0,0001 | 0,0000 |
| Patagonia: general desde divisiones | 0,0369 | 0,0377 | 0,0000 |
| Patagonia: general desde categorías | 0,0213 | 0,0216 | 0,0000 |
| Nacional: general desde regiones | 0,0017 | 0,0017 | 0,0000 |
| Nacional: división 01 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 02 desde regiones | 0,0000 | 0,0001 | 0,0000 |
| Nacional: división 03 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 04 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 05 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 06 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 07 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 08 desde regiones | 0,0000 | 0,0001 | 0,0000 |
| Nacional: división 09 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 10 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 11 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: división 12 desde regiones | 0,0001 | 0,0001 | 0,0000 |
| Nacional: general desde 72 celdas región x división | 0,0000 | 0,0001 | 0,0000 |

## Archivos

- `config/ponderaciones_calibradas.yaml`: pesos exactos.
- `data/processed/pesos_efectivos.csv`: peso de cada región × división, mes a mes.
- `data/processed/incidencias.csv`: aporte de cada región × división a la variación nacional, mes a mes.
