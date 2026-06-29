# Gentrificación en Valparaíso

Nombre: Cristian Soriano \
ROL: 201954014-9

## Entorno local

Este proyecto usa [uv](https://docs.astral.sh/uv/) para manejar ambientes locales. Puede sincronizar los paquetes del proyecto con el siguiente comando:

```{bash}
uv sync
```
Luego puede activar el ambiente virtual con:

```{bash}
source .venv/bin/activate
```

## Estructura del proyecto

El directorio `data/` contiene los datos necesarios. Debido a las limitaciones de espacio de git, no se suben los archivos originales de la encuesta CASEN ni todos los subarchivos de los datos del censo. Sin embargo, el notebook `procesamiento_casen.ipynb` contiene el procesamiento de los datos de la encuesta para reproductibilidad. El notebook `modelo_casen_parques.ipynb` tiene el post procesamiento de los datos de la encuesta CASEN junto con los del MINVU para explicar la gentrificación. Los directorios `tables/` y `figuras/` son usados de ayuda para escribir el informe y poster. En `utils.py` hay algunas funciones de utilidad ocupadas en los notebooks.