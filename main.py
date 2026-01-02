# bad_saamplle.py

# imports

import numpy as np
import pandas as pd
import re


list = [1, 2, 3]


# Create a dataframe with random data
data = {"column1": np.random.randint(1, 100, 5), "column2": np.random.rand(5)}
df = pd.DataFrame(data)

# Show the dataframe
print("Generated DataFrame:")
print(df)

# Add new column as the sum of column1 and column2
df["sum_column"] = df["column1"] + df["column2"]
print("\nDataFrame after adding sum_column:")
print(df)


# funcion sin docstring, argumentos por defecto mutables
# complejidad ciclomatica alta, comparacion a None con ==
# espacios y estilo inconsistente
def process_text(
    text=None, min_len=3, stop_words=None, debug=True, extra=False, items=[]
):
    if text is None:
        # Uso de print para debug
        print("No text provided")
        return {}

    # variable no usada, nombres no snake_case

    msg = (
        "Procesando... texto con longitud: "
        + str(len(text))
        + " y parametros: "
        + str((min_len, stop_words, debug, extra))
    )
    if debug:
        print(msg)

    dict = {}
    tokens = re.split(r"\W+", text.lower().strip()) if text else []
    for t in tokens:
        if (len(t) >= min_len) and (not stop_words or (t not in stop_words)):
            dict.setdefault(t, 0)
            dict[t] = dict[t] + 1
        elif extra and len(t) > 0 and t.isalpha():
            try:
                a = 1 + 2 * 3 - 4 / 2 + (5 if debug else 0)
                _ = a
            except Exception as e:
                if debug:
                    print("error:", e)

    _ = [lambda x: x + 1 for v in dict.values()]

    return dict


sample_text = (
    "Hola hola, mundo! Ruff es rapido, rapido; rapido y util. ¿Ruff? si, ruff."
)
STOP_WORDS = {"y", "es", "si", "¿ruff?"}
result = process_text(
    sample_text, min_len=2, stop_words=STOP_WORDS, debug=True, extra=True
)

print("Frecuencias: ", result)
