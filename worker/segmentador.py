"""Segmentación de una tomo con DentalSegmentator (nnU-Net).

El worker recibe el volumen ya leído, como ndarray, y su espaciado. 
La lectura del DICOM es cosa de la API. Uso:

    segmentador = Segmentador()                       # carga el modelo, una vez al arrancar
    mascaras = segmentador.segmentar(volumen, espaciado)
"""
import gc
from pathlib import Path

import numpy as np
import torch
from nnunetv2.inference.predict_from_raw_data import nnUNetPredictor

MODELO = Path(__file__).resolve().parent / "modelos" / "Dataset112_DentalSegmentator_v100" / "nnUNetTrainer__nnUNetPlans__3d_fullres"
ETIQUETAS = {1: "Cráneo superior", 2: "Maxilar inferior", 3: "Dientes superior", 4: "Dientes inferior", 5: "Nervio dentario (canal mandibular)"}


class Segmentador:
    def __init__(self, modelo=MODELO):
        self.usa_gpu = torch.cuda.is_available()
        # Esta configuración resultó rápida, fiable y limpia
        self.predictor = nnUNetPredictor(
            tile_step_size=0.5,
            # más rápido, con una pérdida pequeña de precisión
            use_mirroring=False,                 
            perform_everything_on_device=False,  
            device=torch.device("cuda", 0) if self.usa_gpu else torch.device("cpu"),
            # sin barra de progreso
            allow_tqdm=False,                   
        )
        self.predictor.initialize_from_trained_model_folder(str(modelo), use_folds=(0,))

    def segmentar(self, volumen, espaciado):
        """volumen: ndarray (z, y, x). espaciado: mm, en el mismo orden que el array (z, y, x).

        Devuelve la máscara (z, y, x), uint8, con las etiquetas 0 (fondo) a 5 (ver ETIQUETAS)."""
        volumen = np.asarray(volumen, dtype=np.float32)
        if volumen.ndim != 3 or len(espaciado) != 3:
            raise ValueError("Se espera un volumen (z, y, x) y un espaciado de tres valores (z, y, x)")
        # nnU-Net quiere (canal, z, y, x)
        mascara = self.predictor.predict_single_npy_array(volumen[None], {"spacing": tuple(float(e) for e in espaciado)})
        return np.asarray(mascara, dtype=np.uint8)

    def cerrar(self):
        """Libera el modelo de la VRAM y la RAM."""
        self.predictor = None
        gc.collect()
        if self.usa_gpu:
            torch.cuda.empty_cache()
