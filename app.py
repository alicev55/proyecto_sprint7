import streamlit as st
import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go

#Leer archivo csv y convertir en un DataFrame
vehicles_data = pd.read_csv('vehicles_us.csv')

#Encabezado de la aplicación
st.header('Datos de anuncios de venta de coches')

#Solicitar al usuario que elija entre histograma o gráfico de dispersión
st.write('Haz click en la casilla para crear un gráfico')


# Crear una casilla de verificación para construir el gráfico
build_hist = st.checkbox('Construir histograma')
build_scatter = st.checkbox('Construir un gráfico de dispersión')

# Lógica a ejecutar cuando se hace clic en la casilla de verificación
if build_hist:
    # Escribir un mensaje en la aplicación
    st.write('Construcción de un histograma para la columna odómetro')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=vehicles_data['odometer'])])

    # Título del gráfico
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)

if build_scatter:
    #Crear un scatterplot
    fig = go.Figure(data=[go.Scatter(x=vehicles_data['odometer'], y=vehicles_data['price'], mode='markers')])

    #Título del gráfico
    fig.update_layout(title_text='Relación entre Odómetro y Precio')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)


