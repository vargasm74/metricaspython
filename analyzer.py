import pandas as pd
import numpy as np
from datetime import datetime

def parse_prometheus(result):

    rows = []

    for item in result["data"]["result"]:

        metric = item["metric"]

        namespace = metric.get("namespace", "")
        pod = metric.get("pod", "")
        container = metric.get("container", "")

        filtered_values = []

        for value in item["values"]:

            timestamp = float(value[0])
            metric_value = float(value[1])

            dt = datetime.fromtimestamp(timestamp)

            #
            # Lunes a Viernes
            #
            is_weekday = dt.weekday() < 5

            #
            # 08:00 -> 17:00
            #
            is_business_hour = 8 <= dt.hour < 17

            if is_weekday and is_business_hour:
                filtered_values.append(metric_value)

        #
        # Sin muestras válidas
        #
        if not filtered_values:
            continue

        #
        # CPU en millicores
        #
        min_cpu = np.min(filtered_values) * 1000

        avg_cpu = np.mean(filtered_values) * 1000

        max_cpu = np.max(filtered_values) * 1000

        p95_cpu = np.percentile(filtered_values, 95) * 1000

        #
        # Recomendaciones
        #
        recommended_request = round(p95_cpu * 1.2, 0)

        recommended_limit = round(max_cpu * 1.3, 0)

        #
        # Guardar fila
        #
        rows.append({

            "namespace": namespace,

            "pod": pod,

            "container": container,

            #
            # Métricas
            #
            "min_cpu_m": round(min_cpu, 1),

            "avg_cpu_m": round(avg_cpu, 1),

            "max_cpu_m": round(max_cpu, 1),

            "p95_cpu_m": round(p95_cpu, 1),

            #
            # Recomendaciones
            #
            "recommended_request_m": int(recommended_request),

            "recommended_limit_m": int(recommended_limit),

            #
            # Samples
            #
            "samples": len(filtered_values)

        })

    return pd.DataFrame(rows)
