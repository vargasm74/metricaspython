# from prometheus import query_range
# from analyzer import parse_prometheus

# CPU_QUERY = """
# sum(
#   rate(
#     container_cpu_usage_seconds_total{
#       container!="POD",
#       namespace="homo-alt"
#     }[5m]
#   )
# ) by (namespace,pod,container)
# """

# result = query_range(CPU_QUERY)

# print(result)

# df = parse_prometheus(result)

# df.to_csv("cpu_report.csv", index=False)

# print("Reporte generado: cpu_report.csv")


# import pandas as pd
# import numpy as np
# from datetime import datetime

import streamlit as st

from prometheus import query_range
from analyzer import parse_prometheus

st.title("Mini Goldilocks")

namespace = st.text_input(
    "Namespace",
    "homo-alt"
)

days = st.slider(
    "Días históricos",
    1,
    30,
    3
)

if st.button("Ejecutar análisis"):

    CPU_QUERY = f"""
    sum(
      rate(
        container_cpu_usage_seconds_total{{
          namespace="{namespace}"
        }}[5m]
      )
    ) by (namespace,pod,container)
    """

    result = query_range(
        CPU_QUERY,
        hours=days * 24,
        step="15m"
    )

    st.write(
        "Series encontradas:",
        len(result["data"]["result"])
    )

    df = parse_prometheus(result)

    st.write(
        "Rows generadas:",
        len(df)
    )

    st.dataframe(df)

    df.to_csv(
        "cpu_business_hours_report.csv",
        index=False
    )

    st.success("Reporte generado")