# \# Proyecto Urban Grocers: Pruebas de creación de kits

# 

# \---

# 

# \## 1. Descripción del proyecto

# 

# Este proyecto consiste en automatizar pruebas de la API de \*\*Urban Grocers\*\* para verificar la creación de kits personales asociados a un usuario.

# 

# Se comprueba que la API acepte nombres válidos y rechace nombres que no cumplan con los requisitos establecidos.

# 

# \---

# 

# \## 2. Archivos del proyecto

# 

# A continuación, se describen los archivos principales del proyecto y su función:

# 

# | Archivo | Descripción |

# |:---|:---|

# | `configuration.py` | Contiene la URL del servidor y las rutas de las solicitudes. |

# | `data.py` | Contiene los datos utilizados en las solicitudes. |

# | `sender\_stand\_request.py` | Contiene las funciones que envían solicitudes a la API. |

# | `create\_kit\_name\_kit\_test.py` | Contiene las nueve pruebas automatizadas. |

# | `README.md` | Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas. |

# | `.gitignore` | Especifica los archivos y carpetas que Git debe ignorar. |

# 

# \---

# 

# \## 3. Requisitos

# 

# Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:

# 

# \- Python instalado.

# \- Las librerías `requests` y `pytest`.

# \- Acceso al servidor de pruebas de Urban Grocers.

# 

# \### 3.1. Instalación de las librerías

# 

# Para instalar las dependencias necesarias, ejecuta el siguiente comando en la terminal:

# 

# ```bash

# python -m pip install requests pytest

# ```

# 

# \---

# 

# \## 4. Cómo ejecutar las pruebas

# 

# Sigue estos pasos para ejecutar las pruebas automatizadas:

# 

# 1\. Abre el proyecto en PyCharm.

# 2\. Abre la terminal del proyecto.

# 3\. Comprueba que el entorno virtual esté activado.

# 4\. Ejecuta el siguiente comando:

# 

# ```bash

# python -m pytest create\_kit\_name\_kit\_test.py -v

# ```

# 

# \*\*Descripción del comando:\*\*

# 

# \- `python -m pytest`: ejecuta pytest mediante Python.

# \- `create\_kit\_name\_kit\_test.py`: especifica el archivo que contiene las pruebas.

# \- `-v`: muestra los resultados en modo detallado (\*verbose\*).

# 

# \---

# 

# \## 5. Resultados esperados

# 

# Las pruebas se dividen en dos categorías principales:

# 

# \### 5.1. Pruebas positivas

# 

# Verifican que la API responda con el código HTTP `201` y que el nombre devuelto coincida con el nombre enviado.

# 

# \### 5.2. Pruebas negativas

# 

# Verifican que la API responda con el código HTTP `400` cuando se envían datos no válidos.

# 

# \### 5.3. Solución de problemas

# 

# Si alguna prueba falla, revisa los siguientes elementos:

# 

# \- El código de respuesta HTTP obtenido.

# \- El mensaje de error devuelto por la API.

# \- La diferencia entre el resultado obtenido y el esperado.

# \- Los datos enviados en la solicitud.

# 

# Esta revisión ayudará a identificar posibles errores en los datos de prueba, las solicitudes o las validaciones implementadas.

# 

# \---

# 

# \## 6. Resumen del proyecto

# 

# El proyecto permite comprobar de forma automatizada el comportamiento de la API de Urban Grocers al crear kits personales.

# 

# Las pruebas verifican tanto la aceptación de nombres válidos como el rechazo de datos no válidos, facilitando la detección de errores y la validación del comportamiento esperado de la API.

# 

# \---

# 

# \*\*Tecnologías utilizadas:\*\* Python, Pytest, Requests y PyCharm.

# 

# 

# python -m pip install requests pytest

# 

# Cómo ejecutar las pruebas

# Abre el proyecto en PyCharm.

# Abre la terminal del proyecto.

# Comprueba que el entorno virtual esté activado.

# 

# Ejecuta el siguiente comando:

# python -m pytest create\_kit\_name\_kit\_test.py -v

# 

# Resultados esperados

# Las pruebas positivas verifican que la API responda con el código HTTP 201 y que el nombre devuelto coincida con el nombre enviado.

# 

# Las pruebas negativas verifican que la API responda con el código HTTP 400 para los datos no válidos.

# 

# Si alguna prueba falla, revisa el código de respuesta y el mensaje de error para identificar la diferencia entre el resultado obtenido y el esperado.

