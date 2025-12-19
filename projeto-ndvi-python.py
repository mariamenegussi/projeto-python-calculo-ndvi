import sys
!{sys.executable} -m pip install rasterio

import rasterio 
import numpy as np
import matplotlib.pyplot as plt

# Caminho para as imagens 
path_red = r"C:/Users/gabri/OneDrive/Documentos/minicurso_python_pap/T23KPR_20250909T130249_B04_10m.jp2"
path_nir= r"C:/Users/gabri/OneDrive/Documentos/minicurso_python_pap/T23KPR_20250909T130249_B08_10m.jp2"

# Abre as imagens usando rastreio
with rasterio.open(path_red) as scr_red, rasterio.open(path_nir) as scr_nir:
    #Lê os dados das bandas como matrizes numpy
    red = scr_red.read(1).astype(float)
    nir = scr_nir.read(1).astype(float)

    # Calcula o NDVI
    ndvi = (nir - red) / (nir + red)

# Plota o mapa do NDVI
plt.imshow(ndvi, cmap='RdYlGn')
plt.colorbar(label='NDVI')
plt.title('Mapa NDVI')
plt.show()