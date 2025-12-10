import yfinance as yf
from datetime import datetime, timedelta
import sys

def obtener_precio_historico_ars(ticker, fecha_str):
    """
    Busca el precio de cierre ajustado de una acción en ARS para una fecha dada.
    """
    # 1. Asegurar que el ticker tenga el formato de la Bolsa de BsAs (.BA)
    # Esto garantiza que el precio venga en PESOS y no en DÓLARES.
    ticker_ars = ticker.upper()
    if not ticker_ars.endswith('.BA'):
        ticker_ars += '.BA'

    print(f"\n🔍 Buscando datos para: {ticker_ars} en la fecha {fecha_str}...")

    try:
        # Convertir texto a objeto fecha
        fecha_obj = datetime.strptime(fecha_str, '%Y-%m-%d')
        
        # yfinance necesita fecha de inicio y fin. 
        # Ponemos fecha_fin como el día siguiente para capturar el día deseado.
        fecha_fin = fecha_obj + timedelta(days=1)

        # 2. Descargar datos
        datos = yf.download(ticker_ars, start=fecha_obj, end=fecha_fin, progress=False)

        # 3. Validar si hay datos (ej. si fue feriado o fin de semana)
        if datos.empty:
            return f"❌ No hay cotización para el {fecha_str}. (Puede ser fin de semana o feriado)."

        # 4. Obtener precio de cierre (Close)
        # Usamos 'Adj Close' para considerar dividendos y splits, o 'Close' para el valor nominal.
        # Aquí usaremos 'Close' para el valor de mercado de ese día.
        precio = datos['Close'].iloc[0]
        
        # Como yfinance a veces devuelve una Serie o un valor escalar dependiendo de la versión
        if hasattr(precio, 'item'):
            precio = precio.item()

        return f"✅ El precio de {ticker_ars} el {fecha_str} fue: $ {precio:,.2f} ARS"

    except ValueError:
        return "❌ Error: El formato de fecha debe ser AAAA-MM-DD."
    except Exception as e:
        return f"❌ Ocurrió un error inesperado: {e}"

# --- Bloque principal para interacción con el usuario ---
if __name__ == "__main__":
    print("--- 📈 Consultor de Precios Históricos en Pesos (Merval/CEDEARs) ---")
    
    t = input("Ingresa el Ticker (ej: GGAL, AAPL, YPFD): ").strip()
    f = input("Ingresa la fecha (AAAA-MM-DD): ").strip()

    resultado = obtener_precio_historico_ars(t, f)
    print("\n" + resultado)
    print("-" * 60)