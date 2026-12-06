# Prueba de concepto notebooks

Ejecutar primero `segmentar.ipynb` y después `explorar_segmentacion.ipynb`

Estos notebooks jupyter se subirán al repo con datos de resultados para que puedan visualizarse. Incluyo aquí unas breves instrucciones por si se desea ejecutarlos en local.

Desde `worker/`, en PowerShell (Python 3.12):

```powershell
#Creamos un entorno virtual y lo activamos
python -m venv .venv
.venv\Scripts\activate

# PyTorch con CUDA, antes y aparte
pip install torch --index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
# jupyter
pip install ipykernel 
# para montarlo como un servidor web local (esto no es necesario si se visualiza en VS Code)
pip install notebook
```


Quedan fuera del repo estos recursos públicos (están en el `.gitignore`):

- `datos/PreDentalSurgery.nrrd`, en la raíz del proyecto.
- `worker/modelos/Dataset112_DentalSegmentator_v100/`, con el modelo de DentalSegmentator.

## Cómo conseguirlos

**Tomo de ejemplo.** Es la tomo de cirugía dental (antes y después) que trae 3D Slicer como dato de prueba:

1. Instalar [3D Slicer](https://download.slicer.org/).
2. Menú *Sample Data* (o módulo `Sample Data`) y descargar *CBCT Dental Surgery*. Carga dos volúmenes: `PreDentalSurgery` y `PostDentalSurgery`.
3. Guardar cada volumen con *File > Save* (o Ctrl+S) como `.nrrd` en `datos/`, con el nombre `PreDentalSurgery.nrrd`. Con la máscara `datos/PreDentalSurgery_mascara.nrrd` que genera el primer notebook se puede abrir también en Slicer.

**Modelo.** Pesos de nnU-Net de DentalSegmentator, publicados en [Zenodo](https://zenodo.org/records/10829675) (`Dataset112_DentalSegmentator_v100.zip`, unos 230 MB). Descargar el zip y descomprimirlo dentro de `worker/modelos/`, desde `worker/`:

```powershell
New-Item -ItemType Directory -Force modelos
# Mover aquí el zip descargado y:
Expand-Archive modelos\Dataset112_DentalSegmentator_v100.zip -DestinationPath modelos
```

Debe quedar `modelos/Dataset112_DentalSegmentator_v100/nnUNetTrainer__nnUNetPlans__3d_fullres/fold_0/checkpoint_final.pth`. El zip puede borrarse después. Si se usa el modelo, hay que citar el [artículo de DentalSegmentator](https://doi.org/10.1016/j.jdent.2024.105130) (lo pide el propio registro de Zenodo)

Se abren con VS Code (kernel: el `.venv` de `worker/`) o con `jupyter lab`, y se ejecutan en orden:

1. `segmentar.ipynb`: segmenta y guarda `datos/<NOMBRE>_mascara.nrrd`. Tarda unos 80 s con GPU.
2. `explorar_segmentacion.ipynb`: cortes, STL (`datos/*.stl`) y vista 3D.

`NOMBRE` está en la primera celda de cada notebook. Si se cambia de tomo hay que cambiarlo en los dos.
