# Indicadores adelantados de alimentos

*Generado el 31/12/2026.*

Para cada clase de alimentos se mide si los precios de góndola de todo el país (SEPA), los precios mayoristas
de verduras y frutas (Mercado Central) y el precio de la hacienda (carne) anticipan el dato de INDEC mejor que la
proyección estadística sola. La prueba es **fuera de muestra**: cada mes se predice con coeficientes estimados
solo con los meses anteriores. El error es el promedio, en puntos porcentuales, de la variación mensual de la
clase en las seis regiones. Una fuente se usa en una clase solo si baja el error al menos 0,02 pp.
Si hay varias que sirven, se usa la mejor (comparadas en los mismos meses) y las otras quedan de respaldo para los
meses en que falta algún dato (por ejemplo, SEPA no tiene abril a junio de 2026).

### Mitad de mes (datos hasta el día 15)

| Clase | Fuentes | Meses evaluados | Error solo estadística (pp) | Error con la fuente (pp) | ¿Se usa? |
|---|---|---|---|---|---|
| Pan y cereales | arr | 15 | 0,66 | 0,67 | no |
| Pan y cereales | fx | 35 | 2,12 | 2,29 | no |
| Pan y cereales | propio | 35 | 2,12 | 1,46 | **sí** |
| Pan y cereales | SEPA | 18 | 0,68 | 0,52 | sí, si falta la anterior |
| Pan y cereales | sepa+fx | 18 | 0,68 | 0,52 | sí, si falta la anterior |
| Pan y cereales | sepa+propio | 18 | 0,68 | 0,48 | sí, si falta la anterior |
| Carnes y derivados | arr | 15 | 1,82 | 1,76 | sí, si falta la anterior |
| Carnes y derivados | arrm | 35 | 2,91 | 2,66 | sí, si falta la anterior |
| Carnes y derivados | hacr | 35 | 2,91 | 1,64 | sí, si falta la anterior |
| Carnes y derivados | mayorista | 35 | 2,91 | 2,45 | sí, si falta la anterior |
| Carnes y derivados | may+may2 | 35 | 2,91 | 2,46 | sí, si falta la anterior |
| Carnes y derivados | maya | 35 | 2,91 | 2,54 | sí, si falta la anterior |
| Carnes y derivados | maya+arrm | 35 | 2,91 | 2,50 | sí, si falta la anterior |
| Carnes y derivados | propio | 35 | 2,91 | 2,60 | sí, si falta la anterior |
| Carnes y derivados | SEPA | 18 | 1,92 | 1,92 | no |
| Carnes y derivados | SEPA + mayorista | 18 | 1,92 | 1,87 | sí, si falta la anterior |
| Carnes y derivados | sepa+propio | 18 | 1,92 | 1,68 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne | 19 | 1,90 | 1,95 | no |
| Carnes y derivados | sepa_carne+hacr | 19 | 1,90 | 1,19 | **sí** |
| Carnes y derivados | sepa_carne+hacr+arrm | 19 | 1,90 | 1,13 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne+may | 19 | 1,90 | 1,92 | no |
| Carnes y derivados | sepa_carne+maya | 19 | 1,90 | 1,62 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne+maya+arrm | 19 | 1,90 | 1,28 | sí, si falta la anterior |
| Leche, lácteos y huevos | arr | 15 | 1,18 | 1,20 | no |
| Leche, lácteos y huevos | propio | 35 | 1,95 | 1,50 | sí, si falta la anterior |
| Leche, lácteos y huevos | SEPA | 18 | 1,19 | 0,69 | **sí** |
| Leche, lácteos y huevos | sepa+fx | 18 | 1,19 | 0,70 | sí, si falta la anterior |
| Leche, lácteos y huevos | sepa+propio | 18 | 1,19 | 0,70 | sí, si falta la anterior |
| Aceites, grasas y manteca | arr | 15 | 0,96 | 0,97 | no |
| Aceites, grasas y manteca | fx | 35 | 2,55 | 2,56 | no |
| Aceites, grasas y manteca | propio | 35 | 2,55 | 2,06 | **sí** |
| Aceites, grasas y manteca | SEPA | 18 | 1,00 | 1,01 | no |
| Aceites, grasas y manteca | sepa+fx | 18 | 1,00 | 1,15 | no |
| Aceites, grasas y manteca | sepa+propio | 18 | 1,00 | 0,97 | sí, si falta la anterior |
| Frutas | arr | 15 | 2,79 | 2,85 | no |
| Frutas | arrm | 20 | 2,78 | 2,68 | sí, si falta la anterior |
| Frutas | mayorista | 7 | 3,78 | 3,60 | sí, si falta la anterior |
| Frutas | may+arrm | 7 | 3,78 | 3,61 | sí, si falta la anterior |
| Frutas | may1 | 7 | 3,78 | 3,60 | sí, si falta la anterior |
| Frutas | propio | 35 | 3,57 | 3,35 | sí, si falta la anterior |
| Frutas | SEPA | 18 | 2,94 | 2,90 | sí, si falta la anterior |
| Frutas | sepa+propio | 18 | 2,94 | 2,80 | sí, si falta la anterior |
| Frutas | sepaf | 19 | 2,94 | 2,58 | sí, si falta la anterior |
| Frutas | sepaf+arrm | 15 | 3,00 | 2,59 | **sí** |
| Frutas | sepaf+may | 3 | 4,46 | 3,42 | no |
| Frutas | sepaf+may+arrm | 3 | 4,46 | 3,39 | no |
| Frutas | sepaf+may1 | 3 | 4,46 | 3,42 | no |
| Verduras, tubérculos y legumbres | arr | 15 | 5,66 | 6,07 | no |
| Verduras, tubérculos y legumbres | arrm | 22 | 6,39 | 5,36 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | mayorista | 7 | 5,60 | 4,08 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | may+arrm | 7 | 5,60 | 4,03 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | may1 | 7 | 5,60 | 3,78 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | propio | 35 | 6,79 | 6,54 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | SEPA | 18 | 6,64 | 6,57 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | sepa+propio | 18 | 6,64 | 7,30 | no |
| Verduras, tubérculos y legumbres | sepaf | 19 | 6,73 | 5,54 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | sepaf+arrm | 16 | 5,75 | 6,03 | no |
| Verduras, tubérculos y legumbres | sepaf+may | 3 | 5,62 | 4,34 | **sí** (con los coeficientes del mes completo) |
| Verduras, tubérculos y legumbres | sepaf+may+arrm | 3 | 5,62 | 11,01 | no |
| Verduras, tubérculos y legumbres | sepaf+may1 | 3 | 5,62 | 4,69 | no |
| Azúcar, dulces y golosinas | arr | 15 | 0,77 | 0,72 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | propio | 35 | 2,27 | 1,78 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | SEPA | 18 | 0,79 | 0,73 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | sepa+fx | 18 | 0,79 | 0,78 | no |
| Azúcar, dulces y golosinas | sepa+propio | 18 | 0,79 | 0,73 | **sí** |
| Café, té, yerba y cacao | arr | 15 | 1,01 | 1,01 | no |
| Café, té, yerba y cacao | fx | 35 | 2,78 | 2,99 | no |
| Café, té, yerba y cacao | propio | 35 | 2,78 | 2,03 | sí, si falta la anterior |
| Café, té, yerba y cacao | SEPA | 18 | 1,01 | 0,79 | sí, si falta la anterior |
| Café, té, yerba y cacao | sepa+fx | 18 | 1,01 | 0,85 | sí, si falta la anterior |
| Café, té, yerba y cacao | sepa+propio | 18 | 1,01 | 0,79 | **sí** |
| Aguas, gaseosas y jugos | arr | 15 | 0,77 | 0,77 | no |
| Aguas, gaseosas y jugos | propio | 35 | 2,15 | 1,80 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | SEPA | 18 | 0,77 | 0,75 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepa+fx | 18 | 0,77 | 0,75 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepa+propio | 18 | 0,77 | 0,68 | **sí** |
| Bebidas alcohólicas | propio | 35 | 2,06 | 1,56 | sí, si falta la anterior |
| Bebidas alcohólicas | SEPA | 18 | 0,86 | 0,63 | sí, si falta la anterior |
| Bebidas alcohólicas | sepa+propio | 18 | 0,86 | 0,61 | **sí** |
| Tabaco | cal | 25 | 1,62 | 0,67 | **sí** |
| Tabaco | cal+propio | 25 | 1,62 | 0,70 | sí, si falta la anterior |
| Tabaco | ipc | 35 | 2,14 | 1,82 | sí, si falta la anterior |
| Tabaco | propio | 35 | 2,14 | 2,26 | no |
| Ropa | fx | 35 | 2,19 | 2,44 | no |
| Ropa | ipc | 35 | 2,19 | 2,30 | no |
| Ropa | ipcl | 35 | 2,19 | 2,24 | no |
| Ropa | propio | 35 | 2,19 | 1,87 | **sí** |
| Ropa | sal | 35 | 2,19 | 2,31 | no |
| Calzado | fx | 35 | 2,34 | 2,63 | no |
| Calzado | ipc | 35 | 2,34 | 2,27 | sí, si falta la anterior |
| Calzado | ipcl | 35 | 2,34 | 2,45 | no |
| Calzado | propio | 35 | 2,34 | 2,02 | **sí** |
| Calzado | sal | 35 | 2,34 | 2,59 | no |
| Alquiler de la vivienda | icl | 35 | 2,58 | 2,32 | sí, si falta la anterior |
| Alquiler de la vivienda | icl+ipc | 35 | 2,58 | 2,25 | sí, si falta la anterior |
| Alquiler de la vivienda | ipc | 35 | 2,58 | 2,27 | sí, si falta la anterior |
| Alquiler de la vivienda | ipcl | 35 | 2,58 | 2,34 | sí, si falta la anterior |
| Alquiler de la vivienda | ipcl+sal | 35 | 2,58 | 2,18 | sí, si falta la anterior |
| Alquiler de la vivienda | propio | 35 | 2,58 | 2,49 | sí, si falta la anterior |
| Alquiler de la vivienda | sal | 35 | 2,58 | 2,17 | **sí** |
| Electricidad, gas y otros combustibles | ipc | 35 | 6,54 | 4,81 | **sí** |
| Electricidad, gas y otros combustibles | ipc2 | 35 | 6,54 | 5,12 | sí, si falta la anterior |
| Electricidad, gas y otros combustibles | propio | 35 | 6,54 | 6,39 | sí, si falta la anterior |
| Equipamiento del hogar | fx | 35 | 2,10 | 2,32 | no |
| Equipamiento del hogar | propio | 35 | 2,10 | 1,61 | **sí** |
| Equipamiento del hogar | sal | 35 | 2,10 | 2,35 | no |
| Limpieza y mantenimiento del hogar | ipc | 35 | 2,20 | 1,53 | sí, si falta la anterior |
| Limpieza y mantenimiento del hogar | propio | 35 | 2,20 | 2,25 | no |
| Limpieza y mantenimiento del hogar | SEPA | 18 | 0,89 | 0,90 | no |
| Limpieza y mantenimiento del hogar | sepa+propio | 18 | 0,89 | 0,80 | **sí** |
| Muebles, textiles y artefactos del hogar | fx | 35 | 1,91 | 2,68 | no |
| Muebles, textiles y artefactos del hogar | ipc | 35 | 1,91 | 2,11 | no |
| Muebles, textiles y artefactos del hogar | propio | 35 | 1,91 | 1,89 | no |
| Muebles, textiles y artefactos del hogar | sal | 35 | 1,91 | 2,09 | no |
| Medicamentos | ipc | 35 | 2,01 | 1,60 | sí, si falta la anterior |
| Medicamentos | propio | 35 | 2,01 | 1,76 | sí, si falta la anterior |
| Medicamentos | SEPA | 18 | 0,88 | 0,53 | sí, si falta la anterior |
| Medicamentos | sepa+propio | 18 | 0,88 | 0,47 | **sí** |
| Prepagas | ipc | 35 | 3,06 | 2,10 | **sí** |
| Prepagas | ipc2 | 35 | 3,06 | 2,45 | sí, si falta la anterior |
| Prepagas | ipcl | 35 | 3,06 | 2,46 | sí, si falta la anterior |
| Prepagas | propio | 35 | 3,06 | 2,98 | sí, si falta la anterior |
| Otros gastos de salud | ipc | 35 | 2,55 | 2,66 | no |
| Otros gastos de salud | ipcl | 35 | 2,55 | 2,62 | no |
| Otros gastos de salud | propio | 35 | 2,55 | 2,68 | no |
| Otros gastos de salud | sal | 35 | 2,55 | 2,66 | no |
| Compra de vehículos | autos | 18 | 1,57 | 0,81 | **sí** |
| Compra de vehículos | fx | 35 | 2,78 | 3,11 | no |
| Compra de vehículos | propio | 35 | 2,78 | 2,55 | sí, si falta la anterior |
| Combustibles | nafta | 30 | 2,04 | 1,54 | **sí** |
| Combustibles | nafta+fx | 30 | 2,04 | 1,54 | sí, si falta la anterior |
| Combustibles | naftal | 30 | 2,04 | 1,54 | sí, si falta la anterior |
| Transporte público | cal | 25 | 2,06 | 1,93 | sí, si falta la anterior |
| Transporte público | cal+propio | 25 | 2,06 | 1,75 | **sí** |
| Transporte público | ipc | 35 | 4,71 | 4,59 | sí, si falta la anterior |
| Transporte público | ipc2 | 35 | 4,71 | 4,61 | sí, si falta la anterior |
| Transporte público | propio | 35 | 4,71 | 4,90 | no |
| Telefonía e internet | fx | 35 | 2,55 | 2,05 | sí, si falta la anterior |
| Telefonía e internet | ipc | 35 | 2,55 | 1,33 | **sí** |
| Telefonía e internet | ipc2 | 35 | 2,55 | 1,80 | sí, si falta la anterior |
| Telefonía e internet | ipcl | 35 | 2,55 | 2,09 | sí, si falta la anterior |
| Telefonía e internet | propio | 35 | 2,55 | 2,21 | sí, si falta la anterior |
| Servicios recreativos y culturales | fx | 35 | 2,82 | 2,81 | no |
| Servicios recreativos y culturales | ipc | 35 | 2,82 | 2,33 | **sí** |
| Servicios recreativos y culturales | ipcl | 35 | 2,82 | 2,66 | sí, si falta la anterior |
| Servicios recreativos y culturales | propio | 35 | 2,82 | 2,70 | sí, si falta la anterior |
| Servicios recreativos y culturales | sal | 35 | 2,82 | 2,67 | sí, si falta la anterior |
| Diarios, libros y papelería | fx | 35 | 1,96 | 2,25 | no |
| Diarios, libros y papelería | ipc | 35 | 1,96 | 1,62 | **sí** |
| Diarios, libros y papelería | ipcl | 35 | 1,96 | 2,01 | no |
| Diarios, libros y papelería | propio | 35 | 1,96 | 1,80 | sí, si falta la anterior |
| Equipos, juguetes y turismo | fx | 35 | 8,70 | 8,56 | **sí** |
| Equipos, juguetes y turismo | ipc | 35 | 8,70 | 8,76 | no |
| Equipos, juguetes y turismo | ipcl | 35 | 8,70 | 8,88 | no |
| Equipos, juguetes y turismo | propio | 35 | 8,70 | 8,84 | no |
| Equipos, juguetes y turismo | sal | 35 | 8,70 | 8,75 | no |
| Educación | ipc | 35 | 3,61 | 3,61 | no |
| Educación | ipcl | 35 | 3,61 | 3,61 | no |
| Educación | propio | 35 | 3,61 | 3,61 | no |
| Educación | sal | 35 | 3,61 | 3,65 | no |
| Restaurantes y comidas fuera del hogar | alim | 18 | 1,01 | 0,85 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | alim1 | 35 | 1,88 | 1,46 | **sí** |
| Restaurantes y comidas fuera del hogar | alim1+sal | 35 | 1,88 | 1,42 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipc | 35 | 1,88 | 1,47 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipc+sal | 35 | 1,88 | 1,48 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipcl | 35 | 1,88 | 1,96 | no |
| Restaurantes y comidas fuera del hogar | propio | 35 | 1,88 | 1,59 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | sal | 35 | 1,88 | 1,89 | no |
| Cuidado personal | ipc | 35 | 2,50 | 1,87 | **sí** |
| Cuidado personal | ipcl | 35 | 2,50 | 2,62 | no |
| Cuidado personal | propio | 35 | 2,50 | 2,90 | no |
| Cuidado personal | sal | 35 | 2,50 | 2,50 | no |
| Cuidado personal | SEPA | 18 | 0,65 | 0,73 | no |
| Cuidado personal | sepa+propio | 18 | 0,65 | 0,69 | no |
| Otros bienes y servicios | fx | 35 | 2,76 | 2,68 | sí, si falta la anterior |
| Otros bienes y servicios | ipc | 35 | 2,76 | 2,02 | **sí** |
| Otros bienes y servicios | propio | 35 | 2,76 | 2,64 | sí, si falta la anterior |
| Otros bienes y servicios | sal | 35 | 2,76 | 2,67 | sí, si falta la anterior |

### Mes completo

| Clase | Fuentes | Meses evaluados | Error solo estadística (pp) | Error con la fuente (pp) | ¿Se usa? |
|---|---|---|---|---|---|
| Pan y cereales | arr | 15 | 0,66 | 0,67 | no |
| Pan y cereales | fx | 35 | 2,12 | 2,24 | no |
| Pan y cereales | propio | 35 | 2,12 | 1,46 | **sí** |
| Pan y cereales | SEPA | 18 | 0,68 | 0,48 | sí, si falta la anterior |
| Pan y cereales | sepa+fx | 18 | 0,68 | 0,48 | sí, si falta la anterior |
| Pan y cereales | sepa+propio | 18 | 0,68 | 0,48 | sí, si falta la anterior |
| Pan y cereales | sepai | 18 | 0,73 | 0,56 | sí, si falta la anterior |
| Pan y cereales | sepai+propio | 18 | 0,73 | 0,51 | sí, si falta la anterior |
| Carnes y derivados | arr | 15 | 1,82 | 1,76 | sí, si falta la anterior |
| Carnes y derivados | arrm | 35 | 2,91 | 2,66 | sí, si falta la anterior |
| Carnes y derivados | hacr | 35 | 2,91 | 1,91 | sí, si falta la anterior |
| Carnes y derivados | mayorista | 35 | 2,91 | 2,47 | sí, si falta la anterior |
| Carnes y derivados | may+may2 | 35 | 2,91 | 2,48 | sí, si falta la anterior |
| Carnes y derivados | maya | 35 | 2,91 | 2,52 | sí, si falta la anterior |
| Carnes y derivados | maya+arrm | 35 | 2,91 | 2,42 | sí, si falta la anterior |
| Carnes y derivados | propio | 35 | 2,91 | 2,60 | sí, si falta la anterior |
| Carnes y derivados | SEPA | 18 | 1,92 | 1,94 | no |
| Carnes y derivados | SEPA + mayorista | 18 | 1,92 | 1,74 | sí, si falta la anterior |
| Carnes y derivados | sepa+propio | 18 | 1,92 | 1,69 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne | 19 | 1,90 | 1,93 | no |
| Carnes y derivados | sepa_carne+hacr | 19 | 1,90 | 1,22 | **sí** |
| Carnes y derivados | sepa_carne+hacr+arrm | 19 | 1,90 | 1,10 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne+may | 19 | 1,90 | 1,77 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne+maya | 19 | 1,90 | 1,57 | sí, si falta la anterior |
| Carnes y derivados | sepa_carne+maya+arrm | 19 | 1,90 | 1,21 | sí, si falta la anterior |
| Leche, lácteos y huevos | arr | 15 | 1,18 | 1,20 | no |
| Leche, lácteos y huevos | propio | 35 | 1,95 | 1,50 | sí, si falta la anterior |
| Leche, lácteos y huevos | SEPA | 18 | 1,19 | 0,73 | sí, si falta la anterior |
| Leche, lácteos y huevos | sepa+fx | 18 | 1,19 | 0,73 | sí, si falta la anterior |
| Leche, lácteos y huevos | sepa+propio | 18 | 1,19 | 0,70 | **sí** |
| Leche, lácteos y huevos | sepai | 18 | 1,18 | 0,84 | sí, si falta la anterior |
| Leche, lácteos y huevos | sepai+propio | 18 | 1,18 | 0,76 | sí, si falta la anterior |
| Aceites, grasas y manteca | arr | 15 | 0,96 | 0,97 | no |
| Aceites, grasas y manteca | fx | 35 | 2,55 | 2,63 | no |
| Aceites, grasas y manteca | propio | 35 | 2,55 | 2,06 | sí, si falta la anterior |
| Aceites, grasas y manteca | SEPA | 18 | 1,00 | 1,00 | no |
| Aceites, grasas y manteca | sepa+fx | 18 | 1,00 | 0,98 | no |
| Aceites, grasas y manteca | sepa+propio | 18 | 1,00 | 0,95 | sí, si falta la anterior |
| Aceites, grasas y manteca | sepai | 18 | 0,99 | 0,77 | **sí** |
| Aceites, grasas y manteca | sepai+propio | 18 | 0,99 | 0,79 | sí, si falta la anterior |
| Frutas | arr | 15 | 2,79 | 2,85 | no |
| Frutas | arrm | 20 | 2,78 | 2,68 | sí, si falta la anterior |
| Frutas | mayorista | 24 | 2,85 | 2,80 | sí, si falta la anterior |
| Frutas | may+arrm | 20 | 2,78 | 2,67 | sí, si falta la anterior |
| Frutas | may1 | 25 | 2,83 | 2,77 | sí, si falta la anterior |
| Frutas | propio | 35 | 3,57 | 3,35 | sí, si falta la anterior |
| Frutas | SEPA | 18 | 2,94 | 2,85 | sí, si falta la anterior |
| Frutas | sepa+propio | 18 | 2,94 | 2,77 | sí, si falta la anterior |
| Frutas | sepaf | 19 | 2,94 | 2,45 | sí, si falta la anterior |
| Frutas | sepaf+arrm | 15 | 3,00 | 2,50 | **sí** |
| Frutas | sepaf+may | 19 | 2,94 | 2,44 | sí, si falta la anterior |
| Frutas | sepaf+may+arrm | 15 | 3,00 | 2,55 | sí, si falta la anterior |
| Frutas | sepaf+may1 | 19 | 2,94 | 2,42 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | arr | 15 | 5,66 | 6,07 | no |
| Verduras, tubérculos y legumbres | arrm | 22 | 6,39 | 5,36 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | mayorista | 22 | 6,39 | 5,01 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | may+arrm | 19 | 5,81 | 5,01 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | may1 | 23 | 6,48 | 4,90 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | propio | 35 | 6,79 | 6,54 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | SEPA | 18 | 6,64 | 6,51 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | sepa+propio | 18 | 6,64 | 7,25 | no |
| Verduras, tubérculos y legumbres | sepaf | 19 | 6,73 | 5,01 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | sepaf+arrm | 16 | 5,75 | 5,85 | no |
| Verduras, tubérculos y legumbres | sepaf+may | 18 | 6,64 | 4,36 | **sí** |
| Verduras, tubérculos y legumbres | sepaf+may+arrm | 15 | 5,95 | 4,01 | sí, si falta la anterior |
| Verduras, tubérculos y legumbres | sepaf+may1 | 19 | 6,73 | 4,09 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | arr | 15 | 0,77 | 0,72 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | propio | 35 | 2,27 | 1,78 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | SEPA | 18 | 0,79 | 0,67 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | sepa+fx | 18 | 0,79 | 0,72 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | sepa+propio | 18 | 0,79 | 0,67 | **sí** |
| Azúcar, dulces y golosinas | sepai | 18 | 0,79 | 0,77 | sí, si falta la anterior |
| Azúcar, dulces y golosinas | sepai+propio | 18 | 0,79 | 0,75 | sí, si falta la anterior |
| Café, té, yerba y cacao | arr | 15 | 1,01 | 1,01 | no |
| Café, té, yerba y cacao | fx | 35 | 2,78 | 3,01 | no |
| Café, té, yerba y cacao | propio | 35 | 2,78 | 2,03 | sí, si falta la anterior |
| Café, té, yerba y cacao | SEPA | 18 | 1,01 | 0,76 | sí, si falta la anterior |
| Café, té, yerba y cacao | sepa+fx | 18 | 1,01 | 0,79 | sí, si falta la anterior |
| Café, té, yerba y cacao | sepa+propio | 18 | 1,01 | 0,75 | **sí** |
| Café, té, yerba y cacao | sepai | 18 | 1,10 | 0,84 | sí, si falta la anterior |
| Café, té, yerba y cacao | sepai+propio | 18 | 1,10 | 0,76 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | arr | 15 | 0,77 | 0,77 | no |
| Aguas, gaseosas y jugos | propio | 35 | 2,15 | 1,80 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | SEPA | 18 | 0,77 | 0,71 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepa+fx | 18 | 0,77 | 0,71 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepa+propio | 18 | 0,77 | 0,67 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepai | 18 | 0,78 | 0,67 | sí, si falta la anterior |
| Aguas, gaseosas y jugos | sepai+propio | 18 | 0,78 | 0,65 | **sí** |
| Bebidas alcohólicas | propio | 35 | 2,06 | 1,56 | sí, si falta la anterior |
| Bebidas alcohólicas | SEPA | 18 | 0,86 | 0,63 | sí, si falta la anterior |
| Bebidas alcohólicas | sepa+propio | 18 | 0,86 | 0,61 | **sí** |
| Tabaco | cal | 25 | 1,62 | 0,59 | **sí** |
| Tabaco | cal+propio | 25 | 1,62 | 0,63 | sí, si falta la anterior |
| Tabaco | ipc | 35 | 2,14 | 1,82 | sí, si falta la anterior |
| Tabaco | propio | 35 | 2,14 | 2,26 | no |
| Ropa | fx | 35 | 2,19 | 2,43 | no |
| Ropa | ipc | 35 | 2,19 | 2,30 | no |
| Ropa | ipcl | 35 | 2,19 | 2,24 | no |
| Ropa | propio | 35 | 2,19 | 1,87 | **sí** |
| Ropa | sal | 35 | 2,19 | 2,31 | no |
| Calzado | fx | 35 | 2,34 | 2,62 | no |
| Calzado | ipc | 35 | 2,34 | 2,27 | sí, si falta la anterior |
| Calzado | ipcl | 35 | 2,34 | 2,45 | no |
| Calzado | propio | 35 | 2,34 | 2,02 | **sí** |
| Calzado | sal | 35 | 2,34 | 2,59 | no |
| Alquiler de la vivienda | icl | 35 | 2,58 | 2,32 | sí, si falta la anterior |
| Alquiler de la vivienda | icl+ipc | 35 | 2,58 | 2,25 | sí, si falta la anterior |
| Alquiler de la vivienda | ipc | 35 | 2,58 | 2,27 | sí, si falta la anterior |
| Alquiler de la vivienda | ipcl | 35 | 2,58 | 2,34 | sí, si falta la anterior |
| Alquiler de la vivienda | ipcl+sal | 35 | 2,58 | 2,18 | sí, si falta la anterior |
| Alquiler de la vivienda | propio | 35 | 2,58 | 2,49 | sí, si falta la anterior |
| Alquiler de la vivienda | sal | 35 | 2,58 | 2,17 | **sí** |
| Electricidad, gas y otros combustibles | ipc | 35 | 6,54 | 4,81 | **sí** |
| Electricidad, gas y otros combustibles | ipc2 | 35 | 6,54 | 5,12 | sí, si falta la anterior |
| Electricidad, gas y otros combustibles | propio | 35 | 6,54 | 6,39 | sí, si falta la anterior |
| Equipamiento del hogar | fx | 35 | 2,10 | 2,27 | no |
| Equipamiento del hogar | propio | 35 | 2,10 | 1,61 | **sí** |
| Equipamiento del hogar | sal | 35 | 2,10 | 2,35 | no |
| Limpieza y mantenimiento del hogar | ipc | 35 | 2,20 | 1,53 | sí, si falta la anterior |
| Limpieza y mantenimiento del hogar | propio | 35 | 2,20 | 2,25 | no |
| Limpieza y mantenimiento del hogar | SEPA | 18 | 0,89 | 0,86 | sí, si falta la anterior |
| Limpieza y mantenimiento del hogar | sepa+propio | 18 | 0,89 | 0,81 | **sí** |
| Muebles, textiles y artefactos del hogar | fx | 35 | 1,91 | 2,60 | no |
| Muebles, textiles y artefactos del hogar | ipc | 35 | 1,91 | 2,11 | no |
| Muebles, textiles y artefactos del hogar | propio | 35 | 1,91 | 1,89 | no |
| Muebles, textiles y artefactos del hogar | sal | 35 | 1,91 | 2,09 | no |
| Medicamentos | ipc | 35 | 2,01 | 1,60 | sí, si falta la anterior |
| Medicamentos | propio | 35 | 2,01 | 1,76 | sí, si falta la anterior |
| Medicamentos | SEPA | 18 | 0,88 | 0,59 | sí, si falta la anterior |
| Medicamentos | sepa+propio | 18 | 0,88 | 0,50 | **sí** |
| Prepagas | ipc | 35 | 3,06 | 2,10 | **sí** |
| Prepagas | ipc2 | 35 | 3,06 | 2,45 | sí, si falta la anterior |
| Prepagas | ipcl | 35 | 3,06 | 2,46 | sí, si falta la anterior |
| Prepagas | propio | 35 | 3,06 | 2,98 | sí, si falta la anterior |
| Otros gastos de salud | ipc | 35 | 2,55 | 2,66 | no |
| Otros gastos de salud | ipcl | 35 | 2,55 | 2,62 | no |
| Otros gastos de salud | propio | 35 | 2,55 | 2,68 | no |
| Otros gastos de salud | sal | 35 | 2,55 | 2,66 | no |
| Compra de vehículos | autos | 18 | 1,57 | 0,81 | **sí** |
| Compra de vehículos | fx | 35 | 2,78 | 3,07 | no |
| Compra de vehículos | propio | 35 | 2,78 | 2,55 | sí, si falta la anterior |
| Combustibles | nafta | 30 | 2,04 | 1,54 | **sí** |
| Combustibles | nafta+fx | 30 | 2,04 | 1,54 | sí, si falta la anterior |
| Combustibles | naftal | 30 | 2,04 | 1,54 | sí, si falta la anterior |
| Transporte público | cal | 25 | 2,06 | 1,93 | sí, si falta la anterior |
| Transporte público | cal+propio | 25 | 2,06 | 1,75 | **sí** |
| Transporte público | ipc | 35 | 4,71 | 4,59 | sí, si falta la anterior |
| Transporte público | ipc2 | 35 | 4,71 | 4,61 | sí, si falta la anterior |
| Transporte público | propio | 35 | 4,71 | 4,90 | no |
| Telefonía e internet | fx | 35 | 2,55 | 2,05 | sí, si falta la anterior |
| Telefonía e internet | ipc | 35 | 2,55 | 1,33 | **sí** |
| Telefonía e internet | ipc2 | 35 | 2,55 | 1,80 | sí, si falta la anterior |
| Telefonía e internet | ipcl | 35 | 2,55 | 2,09 | sí, si falta la anterior |
| Telefonía e internet | propio | 35 | 2,55 | 2,21 | sí, si falta la anterior |
| Servicios recreativos y culturales | fx | 35 | 2,82 | 2,81 | no |
| Servicios recreativos y culturales | ipc | 35 | 2,82 | 2,33 | **sí** |
| Servicios recreativos y culturales | ipcl | 35 | 2,82 | 2,66 | sí, si falta la anterior |
| Servicios recreativos y culturales | propio | 35 | 2,82 | 2,70 | sí, si falta la anterior |
| Servicios recreativos y culturales | sal | 35 | 2,82 | 2,67 | sí, si falta la anterior |
| Diarios, libros y papelería | fx | 35 | 1,96 | 2,23 | no |
| Diarios, libros y papelería | ipc | 35 | 1,96 | 1,62 | **sí** |
| Diarios, libros y papelería | ipcl | 35 | 1,96 | 2,01 | no |
| Diarios, libros y papelería | propio | 35 | 1,96 | 1,80 | sí, si falta la anterior |
| Equipos, juguetes y turismo | fx | 35 | 8,70 | 8,59 | **sí** |
| Equipos, juguetes y turismo | ipc | 35 | 8,70 | 8,76 | no |
| Equipos, juguetes y turismo | ipcl | 35 | 8,70 | 8,88 | no |
| Equipos, juguetes y turismo | propio | 35 | 8,70 | 8,84 | no |
| Equipos, juguetes y turismo | sal | 35 | 8,70 | 8,75 | no |
| Educación | ipc | 35 | 3,61 | 3,61 | no |
| Educación | ipcl | 35 | 3,61 | 3,61 | no |
| Educación | propio | 35 | 3,61 | 3,61 | no |
| Educación | sal | 35 | 3,61 | 3,65 | no |
| Restaurantes y comidas fuera del hogar | alim | 18 | 1,01 | 0,86 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | alim1 | 35 | 1,88 | 1,46 | **sí** |
| Restaurantes y comidas fuera del hogar | alim1+sal | 35 | 1,88 | 1,42 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipc | 35 | 1,88 | 1,47 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipc+sal | 35 | 1,88 | 1,48 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | ipcl | 35 | 1,88 | 1,96 | no |
| Restaurantes y comidas fuera del hogar | propio | 35 | 1,88 | 1,59 | sí, si falta la anterior |
| Restaurantes y comidas fuera del hogar | sal | 35 | 1,88 | 1,89 | no |
| Cuidado personal | ipc | 35 | 2,50 | 1,87 | **sí** |
| Cuidado personal | ipcl | 35 | 2,50 | 2,62 | no |
| Cuidado personal | propio | 35 | 2,50 | 2,90 | no |
| Cuidado personal | sal | 35 | 2,50 | 2,50 | no |
| Cuidado personal | SEPA | 18 | 0,65 | 0,69 | no |
| Cuidado personal | sepa+propio | 18 | 0,65 | 0,66 | no |
| Otros bienes y servicios | fx | 35 | 2,76 | 2,68 | sí, si falta la anterior |
| Otros bienes y servicios | ipc | 35 | 2,76 | 2,02 | **sí** |
| Otros bienes y servicios | propio | 35 | 2,76 | 2,64 | sí, si falta la anterior |
| Otros bienes y servicios | sal | 35 | 2,76 | 2,67 | sí, si falta la anterior |

