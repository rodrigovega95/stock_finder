import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# --- CONFIGURACIÓN ---
# Tu lista de acciones (sin el .BA, el script lo agrega)
lista_tickers = [
    "GOLD", "IBM", "MOLI", "MTCGO", "PATA", 
    "TGSU2", "TXAR", "AMD", "GOLD", "MORI", "YPFD"
]
fecha_objetivo = "2024-12-30"

def generar_reporte_precios(tickers, fecha_str):
    resultados = []
    
    print(f"📊 Generando reporte para el {fecha_str}...\n")
    
    # Preparamos las fechas (Inicio y Fin = día siguiente)
    fecha_obj = datetime.strptime(fecha_str, '%Y-%m-%d')
    fecha_fin = fecha_obj + timedelta(days=1)

    # Eliminamos duplicados de la lista por eficiencia, pero mantenemos el orden
    tickers_unicos = list(dict.fromkeys(tickers))

    for simbolo in tickers_unicos:
        # Formatear ticker para Bolsa de BsAs
        ticker_ars = f"{simbolo.upper()}.BA"
        print(f"   >>> Consultando {ticker_ars}...")

        try:
            # Descargar datos
            datos = yf.download(ticker_ars, start=fecha_obj, end=fecha_fin, progress=False)

            if datos.empty:
                precio = "Sin Datos/Feriado"
                moneda = "-"
            else:
                # Obtener precio de cierre
                val = datos['Close'].iloc[0]
                if hasattr(val, 'item'):
                    val = val.item()
                precio = val
                moneda = "ARS"

            # Guardar en la lista de resultados
            resultados.append({
                "Ticker": ticker_ars,
                "Fecha": fecha_str,
                "Precio Cierre": precio,
                "Moneda": moneda
            })

        except Exception as e:
            resultados.append({
                "Ticker": ticker_ars,
                "Fecha": fecha_str,
                "Precio Cierre": f"Error: {str(e)}",
                "Moneda": "-"
            })

    # --- CREACIÓN DEL EXCEL ---
    df = pd.DataFrame(resultados)
    
    # Nombre del archivo de salida
    nombre_archivo = f"valuacion_acciones_{fecha_str}.xlsx"
    
    # Guardar en Excel
    df.to_excel(nombre_archivo, index=False)
    
    print("\n" + "="*50)
    print(f"✅ ¡Listo! Archivo guardado como: {nombre_archivo}")
    print("="*50)
    print(df) # Muestra una vista previa en la consola

if __name__ == "__main__":
    generar_reporte_precios(lista_tickers, fecha_objetivo)