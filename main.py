import requests
import pandas as pd
import openai

# === CONFIGURACIÓN ===
openai.api_key = ""
capital_total = 200
nivel_riesgo = "medio"
activos = ["bitcoin", "ethereum", "cardano", "solana"]

# Simulación mientras arreglas la cuota
# def generar_estrategia(df, capital, riesgo):
#     return f"Estrategia simulada para ${capital} con riesgo {riesgo}: Distribuir equitativamente entre los activos."

# === FUNCIONES ===
def obtener_precios(activos):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={','.join(activos)}&vs_currencies=usd&include_24hr_vol=true"
    response = requests.get(url)
    data = response.json()
    
    # Crear lista de diccionarios directamente
    registros = []
    for a in activos:
        registros.append({
            "activo": a,
            "precio_usd": data[a]["usd"],
            "volumen_24h": data[a]["usd_24h_vol"]
        })
    
    df = pd.DataFrame(registros)
    return df

def generar_estrategia(df, capital, riesgo):
    info_activos = df.to_dict(orient="records")
    
    prompt = f"""
    Analiza los siguientes datos de criptoactivos para un usuario con ${capital} de capital y nivel de riesgo {riesgo}. 
    Los datos incluyen precio actual y volumen 24h:

    {info_activos}

    Genera:
    1. Distribución del capital (% y $)
    2. Acción recomendada (comprar/mantener/evitar)
    3. Breve explicación de cada decisión
    """

    # Nueva forma de llamar a la API ChatCompletion en openai>=1.0.0
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    
    return response.choices[0].message.content

# === EJECUCIÓN ===
df_precios = obtener_precios(activos)
estrategia = generar_estrategia(df_precios, capital_total, nivel_riesgo)

print("=== Estrategia de Micro-Inversión en Cripto ===")
print(estrategia)
