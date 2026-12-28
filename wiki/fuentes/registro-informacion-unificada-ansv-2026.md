---
title: "Registro de información unificada ANSV 2026 — actividades territoriales reportadas"
type: fuente
tags: [actividades-territoriales, asistencia-tecnica, control-operativo, comites-locales, consejos-territoriales, ppsa, base-de-datos, dci]
fuente_pdf: "Registro de información unificada Agencia Nacional de Seguridad Vial ANSV 2026Sheet1.csv"
status: ingerido
last_updated: 2026-12-28
---

# Registro de información unificada ANSV 2026

Exportación de un formulario de Microsoft Forms en el que el equipo territorial reporta a la Dirección de Coordinación Interinstitucional sus actividades en territorio. Trae **7.821 registros y 180 columnas**, enviados entre el 27-03-2026 y el 24-12-2026. Sirve para responder **qué hizo la ANSV en un municipio o departamento durante 2026** y para los informes de gestión.

**El archivo original no está en este repositorio.** El repositorio es público y el original trae datos personales. Aquí hay dos anexos derivados sin ellos:

- [`registro-unificado-ansv-2026-actividades.csv`](registro-unificado-ansv-2026-actividades.csv): los 7.821 registros, uno por fila, con el `id` original. UTF-8, separador coma.
- [`registro-unificado-ansv-2026-por-municipio.csv`](registro-unificado-ansv-2026-por-municipio.csv): 592 municipios con sus conteos.

Se retiraron: nombre y correo de quien reporta, nombre y cargo del encargado del control, enlaces de evidencia (el nombre del archivo incluye el de esa persona) y todos los textos libres (lugar, detalle, compromisos, observaciones y autoridad escrita a mano), porque algunos nombran a personas. Esa información está en la versión interna del proyecto, `entregables/registro-unificado-2026/`.

## Cómo citar

La base no tiene páginas. La ubicación exacta de un dato es el **Id del registro**: (Agencia Nacional de Seguridad Vial [ANSV], 2026, registro Id 6955). Para un conteo se indican los filtros y la fecha de corte: "corte del 24-12-2026; departamento = SUCRE; instancia = Comité Local; una sesión por municipio y fecha". Antes de afirmar un hecho en un oficio conviene abrir el acta enlazada en la versión interna, porque el registro es un reporte y no el acta.

## Cómo consultar

1. Filtrar `departamento` y `municipio` (en mayúsculas y sin tildes, con Ñ y Ü). **Siempre los dos:** hay municipios homónimos (Villanueva, Riosucio, San Pedro).
2. Excluir `repetido = exacto` y revisar los `posible`.
3. Revisar las filas con `alerta_fecha` antes de citar su fecha.
4. Para el lugar, los compromisos o la evidencia, buscar el `id` en la versión interna.

## Cifras generales

Los conteos excluyen los 29 repetidos exactos: 7.792 registros.

| Grupo | Actividad | Registros |
|---|---|---|
| Control y cumplimiento normativo (4.990) | Asistencia técnica en vía | 3.311 |
| | Actividades de seguimiento | 784 |
| | Acompañamiento a instancias | 551 |
| | Oferta institucional (talleres) | 344 |
| Coordinación para intervención territorial (2.494) | Asistencia técnica | 674 |
| | Instancias | 487 |
| | Mesa de trabajo | 317 |
| | Acompañamiento institucional | 240 |
| | Reunión | 202 |
| | Sensibilización | 149 |
| | Socialización | 107 |
| | Seguimiento | 98 |
| | Estrategia de Intervención de Municipios (EIM) | 85 |
| | Otras (capacitación 53, programa de la ANSV 41, taller 16, requerimiento de autoridad local 11, PMU 9, jornada con privados 5) | 135 |
| Coordinación interinstitucional PPSA (308) | Actividades PPSA | 294 |
| | Oferta de otras direcciones | 14 |

**Sesiones de instancias** (una por territorio y fecha):

| Instancia | Registros | Sesiones distintas | Territorios |
|---|---|---|---|
| Comité Local de Seguridad Vial | 627 | 493 | 335 municipios |
| Comité Departamental | 47 | 38 | 22 departamentos |
| Consejo Territorial | 30 | 24 | 18 departamentos |

Contar registros en vez de sesiones inflaría los comités locales en 134 (27 %): dos equipos distintos reportan a menudo la misma sesión.

## Registros por departamento

IT = Coordinación para intervención territorial; CCN = Control y cumplimiento normativo; CL, CD y CT = sesiones distintas de comité local, comité departamental y consejo territorial.

| Departamento | Municipios | Registros | IT | PPSA | CCN | CL | CD | CT |
|---|---|---|---|---|---|---|---|---|
| Amazonas | 1 | 19 | 11 | 0 | 8 | 0 | 1 | 0 |
| Antioquia | 87 | 653 | 212 | 24 | 417 | 56 | 0 | 2 |
| Arauca | 5 | 169 | 44 | 0 | 125 | 5 | 0 | 2 |
| Archipiélago de San Andrés, Providencia y Santa Catalina | 1 | 15 | 9 | 0 | 6 | 0 | 1 | 1 |
| Atlántico | 13 | 156 | 21 | 0 | 135 | 5 | 4 | 2 |
| Bogotá D. C. | 1 | 222 | 11 | 37 | 174 | 0 | 1 | 0 |
| Bolívar | 23 | 131 | 20 | 0 | 111 | 13 | 0 | 0 |
| Boyacá | 36 | 216 | 68 | 0 | 148 | 28 | 1 | 2 |
| Caldas | 19 | 142 | 91 | 0 | 51 | 26 | 2 | 1 |
| Caquetá | 10 | 202 | 20 | 0 | 182 | 4 | 2 | 0 |
| Casanare | 19 | 318 | 221 | 0 | 97 | 30 | 3 | 1 |
| Cauca | 17 | 152 | 70 | 0 | 82 | 19 | 1 | 1 |
| Cesar | 10 | 268 | 6 | 0 | 262 | 4 | 0 | 1 |
| Chocó | 22 | 260 | 121 | 0 | 139 | 12 | 0 | 0 |
| Córdoba | 17 | 106 | 60 | 0 | 46 | 14 | 2 | 1 |
| Cundinamarca | 43 | 241 | 46 | 15 | 180 | 19 | 0 | 0 |
| Guainía | 2 | 13 | 7 | 0 | 6 | 4 | 1 | 0 |
| Guaviare | 4 | 228 | 20 | 7 | 201 | 7 | 0 | 0 |
| Huila | 25 | 244 | 62 | 0 | 182 | 25 | 1 | 0 |
| La Guajira | 14 | 234 | 70 | 0 | 164 | 21 | 1 | 2 |
| Magdalena | 8 | 174 | 69 | 0 | 105 | 15 | 2 | 0 |
| Meta | 12 | 218 | 1 | 7 | 210 | 6 | 0 | 0 |
| Nariño | 23 | 534 | 246 | 2 | 286 | 25 | 4 | 2 |
| Norte de Santander | 34 | 598 | 302 | 11 | 285 | 40 | 1 | 0 |
| Putumayo | 13 | 215 | 72 | 0 | 143 | 16 | 1 | 1 |
| Quindío | 10 | 152 | 42 | 0 | 110 | 8 | 1 | 1 |
| Risaralda | 9 | 161 | 45 | 0 | 116 | 8 | 2 | 1 |
| Santander | 33 | 387 | 109 | 0 | 278 | 19 | 0 | 0 |
| Sucre | 21 | 406 | 210 | 0 | 196 | 25 | 2 | 1 |
| Tolima | 39 | 694 | 143 | 177 | 374 | 34 | 1 | 1 |
| Valle del Cauca | 18 | 228 | 58 | 28 | 142 | 4 | 0 | 0 |
| Vaupés | 2 | 7 | 7 | 0 | 0 | 1 | 3 | 1 |
| Vichada | 1 | 29 | 0 | 0 | 29 | 0 | 0 | 0 |
| **Total** | **592** | **7792** | **2494** | **308** | **4990** | **493** | **38** | **24** |

## Límites y alertas

1. **La ausencia de registros no prueba que no hubo actividad.** Se compararon 43 actas de comités locales de septiembre y octubre de 2026 (nombre del archivo) con la base. 37 tienen registro de la instancia en la misma fecha, con un día de tolerancia. Faltan Mistrató, Monterrey, Villa del Rosario y Villanueva (Casanare); Riosucio (Caldas, Id 6894) y Suaita (Id 7184) figuran con otra fecha. No se debe responder a un peticionario "la ANSV no ha actuado en su municipio" solo con esta base.
2. **El reporte cae al final del año:** 1.328 registros con fecha de mayo, 557 de septiembre, 145 de noviembre y 33 de diciembre. `[INCIERTO: la base no indica si bajó la actividad, el número de contratistas o el reporte.]` No sirve para medir diciembre.
3. **Registro tardío:** la mediana entre la actividad y su registro es de 12 días y 1.573 registros superan 30 días. Lo anterior al 27-03-2026 se cargó de forma retroactiva.
4. **Fechas con error:** 107 registros tienen fecha de actividad posterior a la de envío y 27 tienen fecha anterior a 2026 (una de 2024). No se corrigieron, están marcados en `alerta_fecha`. Ejemplo: el Id 7252 (Comité Departamental del Atlántico) dice 30-10-2026; el nombre del archivo del acta dice 30-09-2026.
5. **Repetidos:** 29 filas idénticas a otra (`exacto`) y 381 con la misma persona, fecha, municipio, actividad, lugar y hora (`posible`). Estas últimas siguen en los conteos.
6. **No hay comparendos ni inmovilizaciones.** La columna "Conteo de comparendos impuestos" está vacía en todos los registros. Tampoco hay campo de resultado ni de siniestralidad: la base mide actividad, no efecto.
7. **Número de sesión poco fiable:** en 25 municipios la "1.ª sesión" del comité local aparece con más de una fecha. Conviene citar la fecha y no el ordinal.
8. **Personas:** los actores viales se escribieron en formatos distintos. "8/2" se sumó como hombres y mujeres, `[INCIERTO: inferido de respuestas como "48 hombres / 12 mujeres"; el formulario no lo explica]`. Son personas reportadas, no únicas; no se deben sumar asistentes, hombres y mujeres, y actores viales, porque salen de preguntas distintas. Hay valores altos sin verificar, como 1.788 asistentes (Id 2106) o 1.902 peatones (Id 3364).
9. **Tipo de control:** el formulario usó dos catálogos con numeración distinta ("C 1" es campañas pedagógicas en uno e infracciones en el otro). Se unificó por el texto. "Control de velocidad" tiene solo 9 registros, pero hay 149 asistencias en límites de velocidad clasificadas en `detalle_actividad`.
10. **Autoridad presente:** es una clasificación por palabras clave de un texto libre; 261 registros quedaron como "Otra o sin clasificar".

## Columnas del CSV de actividades

`id`, `fecha_actividad`, `fecha_registro`, `region`, `departamento`, `municipio`, `ambito`, `modalidad`, `grupo`, `actividad`, `detalle_actividad`, `tipo_control`, `instancia`, `sesion`, `tipo_sesion`, `autoridad_presente`, `asistentes` (solo IT), `hombres` y `mujeres` (acciones en vía distintas de A4 control en vía, y talleres), `motociclistas` a `peatones` (solo A4 control en vía), `ppsa_*` (solo PPSA), `herramienta`, `dias_hasta_registro`, `alerta_fecha`, `repetido`.

## Conexiones

- [DCI](../entidades/dci-direccion-coordinacion-interinstitucional.md): dependencia que recibe los reportes.
- [Organismos y autoridades de tránsito](../conceptos/organismos-y-autoridades-de-transito.md): destinatarios de la asistencia técnica en vía y los talleres.
- [Plan 365](../conceptos/plan-365.md): marco del control en vía en fechas especiales.

## Referencia

Agencia Nacional de Seguridad Vial. (2026). *Registro de información unificada ANSV 2026* [Conjunto de datos no publicado; exportación con registros hasta el 24-12-2026].
