# OdontoSTL

Aplicación web que segmenta estudios dentales (DICOM) con DentalSegmentator y muestra el resultado en 3D, con descarga en STL. Proyecto intermodular de DAW.

| Carpeta | Contenido |
| --- | --- |
| `api/` | API (FastAPI, PostgreSQL) |
| `worker/` | Segmentación en el equipo con GPU |
| `frontend/` | Cliente web |
| `deploy/` | Docker Compose: `servidor/` y `worker/` |

## Arrancar en local

1. Copiar `.env.example` como `.env` y rellenarlo.
2. En `deploy/servidor/`: `docker compose up` *(pendiente del S1)*
