
## Resultado
Prometheus → Python → análisis → recomendaciones

### arquitectura

Prometheus API
      ↓
Python script
      ↓
Traer métricas 5h
      ↓
Pandas DataFrame
      ↓
Calcular:
- avg
- min
- max
- p95
      ↓
Mostrar reporte



Instalar 

pip install requests 
pip install pandas 
pip install numpy 
pip install tabulate