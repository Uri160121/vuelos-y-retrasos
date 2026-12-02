# Proyecto 3: Vuelos y Retrasos

Manejo Masivo de Datos (UPQ) · Uriel Moreno González · IDIA 222 · Prof. José Javier Moya Moya

**Repositorio:** https://github.com/Uri160121/vuelos-y-retrasos

Análisis con **PySpark (DataFrames)** de 1.391.578 vuelos domésticos de EE.UU. (enero a marzo): retrasos por estado,
ranking de destinos por aeropuerto con Window Functions, consulta SQL y retraso por hora del día.

## Qué resuelve el notebook (`vuelos_retrasos.ipynb`)
1. Carga y exploración de `departure_delays.csv` y `airport-codes-na.tsv` (con las trampas del dataset: `date` como texto y `lineSep="\r"`).
2. Left join por IATA, verificando que no se pierden ni duplican vuelos (1.391.578 antes y después; 14.416 vuelos de 13 orígenes no están en la tabla).
3. Categoría de retraso con `when/otherwise` (A tiempo, Leve, Moderado, Severo).
4. Retraso medio y % de vuelos severos por estado.
5. Top 5 de destinos con mayor retraso por aeropuerto (`Window` + `rank()`).
6. Consulta con `spark.sql()` sobre una vista temporal (ruta con más vuelos: SFO → LAX).
7. Bonus: retraso por franja horaria y por hora (la tarde y la noche se retrasan más que la mañana).

## Datos
No se suben al repositorio (`DATOS/` está en `.gitignore`). La primera celda del notebook los descarga con `wget`; también a mano:

```bash
mkdir -p DATOS
wget "https://raw.githubusercontent.com/josepgarcia/datos/main/departure_delays.csv" -P ./DATOS
wget "https://raw.githubusercontent.com/josepgarcia/datos/main/airport-codes-na.tsv" -P ./DATOS
```

## Cómo ejecutarlo
Requisitos: Python 3.12, Java 17, `pyspark==3.5.3`, `jupyter`.

```bash
python -m venv venv && source venv/bin/activate
pip install pyspark==3.5.3 jupyter
jupyter notebook vuelos_retrasos.ipynb     # Kernel > Restart & Run All (tarda menos de 1 minuto)
```

Se usa `spark.driver.memory=4g` y `cache()` del DataFrame unido.

## Archivos
- `vuelos_retrasos.ipynb`: notebook ejecutado con todas las salidas.
- `vuelos_retrasos.pdf`: portada + notebook exportado (se genera con `python construir_pdf.py <url-del-repo>`).
- `COMO_PRESENTAR.md`: guía para presentarlo en clase.
