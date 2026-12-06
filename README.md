# Sistema de recomendación de productos

Proyecto educativo que usa Python, pandas y `KNeighborsClassifier` de scikit-learn para recomendar productos con características numéricas similares.

## Requisitos

- Python 3.10 o posterior.
- Git y Visual Studio Code.
- Una cuenta de GitHub. El plan gratuito de Copilot es opcional para ejecutar el proyecto; actívalo desde [github.com/features/copilot](https://github.com/features/copilot) si la actividad requiere mostrar su uso.

## Archivos del proyecto

| Archivo | Descripción |
| --- | --- |
| `recommendation_system.py` | Entrena el modelo KNN y contiene la función `recommend()`. |
| `products.csv` | Datos de ejemplo con productos, tres características y su categoría. |
| `requirements.txt` | Dependencias necesarias para ejecutar el ejemplo. |

## Preparar el entorno

Abre la terminal de VS Code en la carpeta del repositorio y ejecuta:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Si PowerShell impide activar el entorno virtual, puedes instalar las dependencias con `py -m pip install -r requirements.txt` y ejecutar el script con `py`.

## Ejecutar el ejemplo

```powershell
py recommendation_system.py
```

El programa busca productos similares a `Laptop` y muestra sus nombres, categorías y distancia. Un valor de distancia más pequeño indica productos más parecidos según las características usadas.

## Cómo funciona

1. pandas carga `products.csv`. El archivo debe tener las columnas `product`, `feature1`, `feature2`, `feature3` y `label`.
2. `KNeighborsClassifier` aprende a asociar las tres características numéricas con una categoría.
3. La función `recommend()` encuentra el producto solicitado y consulta sus vecinos más cercanos.
4. Se muestran primero los vecinos de la categoría predicha; si no hay otros productos de esa categoría, se muestran los más cercanos disponibles.

Las características del CSV son valores didácticos, no mediciones reales. En un proyecto real, reemplázalas por datos relevantes y comparables.

También puedes usar la función desde otro archivo o desde una sesión de Python:

```python
from recommendation_system import recommend

print(recommend("Laptop", n_recommendations=3))
```

Si el producto no existe, el CSV está incompleto o el número de recomendaciones no es válido, la función informa el error en lugar de ocultarlo.

## Proceso de la actividad

1. Activar Copilot Free en GitHub si la actividad lo solicita; un docente también puede aceptar una cuenta de estudiante elegible.
2. Crear el repositorio `AI_Project` en GitHub con un README y clonarlo en el computador. Este proyecto se preparó dentro de la carpeta clonada.
3. Abrir la carpeta local en VS Code y revisar los archivos del proyecto.
4. Pedir a Copilot un ejemplo de recomendación de productos con `KNeighborsClassifier`, `pandas` y una función `recommend()`. Revisar las sugerencias y comprobar que el código funciona con el CSV de prueba.
5. Completar este README con la evidencia real del proceso, incluyendo las capturas indicadas abajo.
6. Guardar y subir los archivos:

```powershell
git add .
git commit -m "Add recommendation system example"
git push -u origin main
```

El repositorio ya clonado tiene configurado `origin`; no hace falta ejecutar `git remote add origin`. Verifica que el repositorio sea público o que el docente tenga acceso antes de entregar el enlace.

## Capturas para la entrega

Guarda tus capturas reales en `assets/screenshots/` e insértalas aquí para que formen parte del README publicado. No incluyas contraseñas, tokens ni datos personales sensibles.

| Captura sugerida | Qué debe mostrar |
| --- | --- |
| `01-copilot.png` | Copilot activo en VS Code y la solicitud usada para generar o revisar el ejemplo. |
| `02-archivos.png` | El proyecto abierto en VS Code con el script y `products.csv`. |
| `03-ejecucion.png` | La terminal ejecutando el script y las recomendaciones impresas. |
| `04-github.png` | El repositorio en GitHub con los archivos subidos. |

Para insertar una captura, agrega en esta sección una línea como `![Ejecución del sistema](assets/screenshots/03-ejecucion.png)` después de copiar tu imagen a esa ruta. Las capturas son evidencia personal: tómala en tu propio VS Code y en tu cuenta de GitHub.

## Entrega

Comparte la URL del repositorio con el docente. Si se solicita, prepara además el documento Word o TXT con tus datos y el enlace, y súbelo al espacio de entrega del curso.
