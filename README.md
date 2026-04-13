# proyecto_sprint7

## Título del proyecto
Datos de anuncios de ventas de coches

## Descripción del proyecto
Este proyecto consiste en mostrar gráficos leídos de un DataFrame cargado con anterioridad (vehicles_data) el cual está leyendo la información del csv "vehicles_us.csv". Con esto se crea una aplicación que permite seleccionar casillas para mostrar determinados tipos de gráficos, ya sea que solo seleccione 1 o más casillas.

## Funcionalidades
El usuario interactúa con casillas de verificación para poder seleccionar la visualización de su preferencia, ya sea que seleccione gráfico de dispersión o histograma, incluso ambos.

## Tecnologías utilizadas
Streamlit, Pandas y Plotly

## Instalación
Para ejecutar esta aplicación localmente, necesitas instalar las siguientes dependencias:

### Requisitos previos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Instalación de dependencias
1. Clona este repositorio en tu máquina local
2. Navega al directorio del proyecto
3. Instala las dependencias ejecutando:

```bash
pip install -r requirements.txt
```

## Despliegue

### Aplicación en vivo
La aplicación está desplegada en Render y puede accederse en:
[https://proyecto-sprint7-ugi2.onrender.com/](https://proyecto-sprint7-ugi2.onrender.com/)

### Ejecutar localmente
Para ejecutar la aplicación en tu máquina local:

1. Asegúrate de haber instalado las dependencias (ver sección Instalación)
2. Ejecuta el siguiente comando en la terminal:

```bash
streamlit run app.py
