# Cómo presentar el proyecto en clase

## Abrir y correr el notebook
```bash
cd ~/spark-rdd/vuelos
source ~/spark-rdd/venv/bin/activate
jupyter notebook vuelos_retrasos.ipynb      # o: jupyter lab
```
En el menú: **Kernel → Restart & Run All** (menos de 1 minuto; la primera celda descarga los datos si faltan).
Las salidas ya están guardadas, así que puede enseñarse sin re-ejecutar. Al terminar: cerrar el navegador y `Ctrl+C` en la terminal
(la última celda hace `spark.stop()`).

## Qué decir en cada actividad
1. **Carga:** dos trampas. `date` es `MMDDHHmm`; con `inferSchema` se lee como entero y pierde el cero (`01011245` → `1011245`), por eso se carga como texto. El TSV usa `\r`: se deja `lineSep="\r"` explícito (Spark 3.5.3 también lo lee bien sin la opción). Tiene 526 aeropuertos, no 525.
2. **Join:** `left join` y no `inner`: 14.416 vuelos de 13 orígenes (SJU, KOA, ITO, STT...) no están en la tabla; con inner se perderían sin aviso. Se muestra que antes y después hay 1.391.578 vuelos. `Big` está duplicado 3 veces pero ningún vuelo sale de `Big`; igualmente se elimina. DCA e IAD están en la tabla con `State` nulo. Decisión: todo eso se agrupa como "Desconocido" (45.661 vuelos) y no se inventa un estado.
3. **Categorías:** `when/otherwise` en cascada; los retrasos negativos (668.729) y 0 (131.122) van a "A tiempo". Las 4 categorías suman el total y no hay nulos.
4. **Estados:** retraso medio y % severo, con número de vuelos. Ojo con estados de pocos vuelos (VT, WV): su promedio no es representativo. Illinois es el peor entre los grandes.
5. **Window:** `partitionBy("origin").orderBy(desc)` + `rank()`, `rank <= 5`. Explicar `rank` vs `row_number` con el ejemplo de empates (ALB). Mencionar que sin filtro dominan rutas de pocos vuelos y se muestra una variante con ≥ 30 vuelos.
6. **SQL:** vista temporal `vuelos_final` y `GROUP BY origin, destination ORDER BY COUNT(*) DESC`; la ruta con más vuelos es SFO → LAX (3.232).
7. **Bonus:** franjas madrugada/mañana/tarde/noche. Mañana 7,27 min, tarde 15,26, noche 16,16: sí, se retrasa más por la tarde/noche; el máximo es a las 19:00.
8. **Conclusiones:** los datos son solo enero–marzo; no se generaliza a otras temporadas ni se afirman causas.

## Posibles preguntas
- *¿Por qué `cache()`?* El DataFrame unido se reutiliza en todas las actividades.
- *¿Por qué `date` como string?* Para no perder el cero inicial y poder usar `substring`.
- *¿Qué pasa con los vuelos sin estado?* Se conservan como "Desconocido".
