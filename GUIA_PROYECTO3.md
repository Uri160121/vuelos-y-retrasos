# Proyecto 3: Vuelos y Retrasos (enunciado del curso)

Fuente: https://javivetech.notion.site/Proyectos-Aplicados-41d96afad3f68003bfa0f85c1f6fb4c9
(copiado aquí porque la página de Notion necesita JavaScript y no se puede leer desde la terminal)

Analizarás un dataset real de vuelos domésticos en EE.UU. para encontrar patrones de retrasos por aeropuerto, estado y temporada — un clásico de análisis con DataFrames.

Objetivos de aprendizaje:
- Joins entre DataFrames con esquemas distintos.
- Agregaciones con groupBy + agg.
- Window Functions para rankings dentro de grupos.
- when/otherwise para categorizar datos.
- SQL Interoperabilidad.

> Dataset: vuelos domésticos EE.UU. — real, verificado en el repo.

```python
!wget "https://raw.githubusercontent.com/josepgarcia/datos/main/departure_delays.csv" -P ./DATOS
!wget "https://raw.githubusercontent.com/josepgarcia/datos/main/airport-codes-na.tsv" -P ./DATOS
```

- departure_delays.csv (1.391.578 filas): date,delay,distance,origin,destination. date viene como MMDDHHmm (ej. 01011245 = 1 de enero, 12:45) — sin separadores, tendrás que parsearlo tú.
- airport-codes-na.tsv (525 aeropuertos): City, State, Country, IATA, separado por tabulador.

> airport-codes-na.tsv usa saltos de línea \r (formato Mac clásico), no \n. Si Spark lo lee como una sola fila gigante, añade la opción .option("lineSep", "\r") al leerlo.

## Actividades

1. Carga y exploración: lee ambos ficheros con el separador correcto (, y \t), con cabecera e inferencia de esquema. Muestra el esquema y cuenta filas de cada uno.
2. Join: cruza departure_delays con airport-codes-na por el código IATA (origin ↔ IATA) para añadir la ciudad y el estado de origen a cada vuelo.
3. Categoriza el retraso con when/otherwise: delay <= 0 → "A tiempo", 0 < delay <= 15 → "Leve", 15 < delay <= 60 → "Moderado", delay > 60 → "Severo".
4. Agregaciones: calcula el retraso medio por estado de origen (State), y el porcentaje de vuelos "Severo" por estado. Ordena de mayor a menor.
5. Window Functions: para cada aeropuerto de origen, calcula el ranking de sus 5 destinos con mayor retraso medio (Window.partitionBy("origin").orderBy(...)+rank()).
6. SQL: registra el DataFrame final como vista temporal y responde con spark.sql(): ¿cuál es la ruta (origen-destino) con más vuelos registrados?

> Bonus: la columna date tiene formato MMDDHHmm. Extrae la hora del día (HH) y comprueba si los vuelos de la tarde/noche tienen más retraso que los de la mañana.

## Evaluación

| Criterio | Descripción | Puntos |
|---|---|---|
| Join correcto | Cruza vuelos con aeropuertos sin perder ni duplicar filas indebidamente. | 25% |
| Categorización | when/otherwise aplicado correctamente a los 4 niveles de retraso. | 20% |
| Agregaciones | Cálculos de retraso medio y % de severos por estado, bien ordenados. | 20% |
| Window Functions | Ranking de destinos por aeropuerto correctamente particionado y ordenado. | 25% |
| SQL | Consulta spark.sql() correcta sobre la vista temporal. | 10% |

## Autoevaluación

- ¿Verifiqué que el join no duplicó vuelos por aeropuertos con el mismo IATA?
- ¿Probé el parseo del lineSep de airport-codes-na.tsv antes de asumir que el fichero se leyó bien?
- ¿Mis categorías de retraso cubren todos los casos (incluyendo negativos)?

## Entrega (común a todos los proyectos aplicados)

Para cada proyecto que te asignen:

1. Ejecuta todas las celdas de tu notebook (que se vean las salidas).
2. Sube tu proyecto a un repositorio de GitHub:
   - Incluye el notebook (.ipynb), y un README.md corto explicando qué resuelve.
   - No subas los datasets pesados (añade una carpeta DATOS/ a tu .gitignore) — el código ya trae el wget para descargarlos.
   - Copia el link del repositorio.
3. Exporta tu notebook a PDF: en Jupyter, menú File → Save and Export Notebook As… → PDF, o por terminal jupyter nbconvert --to pdf tu_notebook.ipynb.
4. Sube ese PDF a Classroom (no el .ipynb), con el link de tu repo de GitHub al principio del documento. Si entregas varios proyectos juntos, puedes combinarlos en un único PDF.
5. Trae tu código corriendo para mostrarlo en clase, de forma presencial, al profesor.

## Referencias

- Chambers, B., & Zaharia, M. (2018). Spark: The definitive guide: Big data processing made simple. O'Reilly Media.
- Apache Software Foundation. (s.f.). Spark SQL, DataFrames and Datasets guide. https://spark.apache.org/docs/latest/sql-programming-guide.html
