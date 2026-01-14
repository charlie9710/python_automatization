import pandas as pd
import urllib.request

#Este script saca los datos de wikipedia de los simpson y te los da en forma de tabla.

# Configurar pandas para mostrar más datos
pd.set_option('display.max_rows', None)      # Mostrar todas las filas
pd.set_option('display.max_columns', None)   # Mostrar todas las columnas
pd.set_option('display.width', None)         # Ancho automático
pd.set_option('display.max_colwidth', None)  # Mostrar contenido completo de las columnas

# Set a proper User-Agent header
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

url = 'https://es.wikipedia.org/wiki/Anexo:Episodios_de_Los_Simpson'

# Create a request with headers and fetch the content
req = urllib.request.Request(url, headers=headers)
with urllib.request.urlopen(req) as response:
    html_content = response.read()

# Read the HTML tables from the content
simpsons = pd.read_html(html_content)

# Now you can work with the data
print(f"Found {len(simpsons)} tables")

print(simpsons[4])

