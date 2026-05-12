import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Importar los datos desde epa-sea-level.csv
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Crear el diagrama de dispersión (Scatter Plot)
    # Eje x: 'Year', Eje y: 'CSIRO Adjusted Sea Level'
    plt.figure(figsize=(12, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10, label='Original Data')

    # 3. Primera línea de mejor ajuste (Usando todos los datos disponibles)
    # Obtenemos la pendiente e intersección para la serie completa
    res_total = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Creamos una serie de años que vaya desde el primer año (1880) hasta 2050
    years_extended = pd.Series([i for i in range(1880, 2051)])
    
    # Ecuación de la recta: y = pendiente * x + intersección
    line_total = res_total.slope * years_extended + res_total.intercept
    plt.plot(years_extended, line_total, 'r', label='Best Fit Line 1 (1880-2050)')

    # 4. Segunda línea de mejor ajuste (Usando datos desde el año 2000 en adelante)
    # Filtramos el DataFrame para obtener solo registros del año 2000 hacia adelante
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Creamos una serie de años que vaya desde el 2000 hasta 2050
    years_recent_extended = pd.Series([i for i in range(2000, 2051)])
    
    # Calculamos la línea para los datos recientes
    line_recent = res_recent.slope * years_recent_extended + res_recent.intercept
    plt.plot(years_recent_extended, line_recent, 'green', label='Best Fit Line 2 (2000-2050)')

    # 5. Añadir etiquetas, título y leyenda
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # 6. Guardar la imagen y retornar el objeto Axes para las pruebas
    plt.savefig('sea_level_plot.png')
    return plt.gca()

