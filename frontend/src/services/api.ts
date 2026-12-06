const BASE = import.meta.env.VITE_API_URL ?? '/api'

async function peticion<T>(ruta: string, init?: RequestInit): Promise<T> {
  const r = await fetch(`${BASE}${ruta}`, init)
  if (!r.ok) throw new Error(`${r.status} ${r.statusText}`)
  return r.json() as Promise<T>
}

export interface Estudio {
  id: string
  estado: 'pendiente' | 'procesando' | 'listo' | 'error'
  creado: string
}

export const api = {
  listarEstudios: () => peticion<Estudio[]>('/estudios'),
  subirEstudio: (archivo: File) => {
    const datos = new FormData()
    datos.append('archivo', archivo)
    return peticion<Estudio>('/estudios', { method: 'POST', body: datos })
  },
  urlStl: (id: string, etiqueta: number) => `${BASE}/estudios/${id}/stl/${etiqueta}`,
}
