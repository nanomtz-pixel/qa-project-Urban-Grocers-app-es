# Proyecto Urban Grocers: Pruebas de creación de kits

---

## 1. Descripción del proyecto

Este proyecto consiste en automatizar pruebas de la API de **Urban Grocers** para verificar la creación de kits personales asociados a un usuario.

Se comprueba que la API acepte nombres válidos y rechace nombres que no cumplan con los requisitos establecidos.

## 2. Archivos del proyecto

A continuación, se describen los archivos principales del proyecto y su función:

| Archivo | Descripción |
|---|---|
| `configuration.py` | Contiene la URL del servidor y las rutas de las solicitudes. |
| `data.py` | Contiene los datos utilizados en las solicitudes. |
| `sender_stand_request.py` | Contiene las funciones que envían solicitudes a la API. |
| `create_kit_name_kit_test.py` | Contiene las nueve pruebas automatizadas. |
| `README.md` | Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas. |
| `.gitignore` | Especifica los archivos y carpetas que Git debe ignorar. |

## 3. Requisitos

Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:

- Python instalado.
- Las librerías `requests` y `pytest`.
- Acceso al servidor de pruebas de Urban Grocers.

### 3.1. Instalación de las librerías

Ejecuta el siguiente comando en la terminal para instalar las dependencias necesarias:

```bash
python -m pip install requests pytest
```

## 4. Cómo ejecutar las pruebas

Sigue estos pasos para ejecutar las pruebas automatizadas:

1. Abre el proyecto en PyCharm.
2. Abre la terminal del proyecto.
3. Comprueba que el entorno virtual esté activado.
4. Ejecuta el siguiente comando:

```bash
python -m pytest create_kit_name_kit_test.py -v
```

Este comando ejecuta las pruebas definidas en `create_kit_name_kit_test.py` y muestra los resultados en modo detallado gracias a la opción `-v`.

## 5. Resultados esperados

Las pruebas se dividen en dos categorías:

### Pruebas positivas

Verifican que la API responda con el código HTTP `201` y que el nombre devuelto coincida con el nombre enviado.

### Pruebas negativas

Verifican que la API responda con el código HTTP `400` cuando se envían datos no válidos.

### Solución de problemas

Si alguna prueba falla, revisa los siguientes elementos:

- El código de respuesta HTTP obtenido.
- El mensaje de error devuelto por la API.
- La diferencia entre el resultado obtenido y el resultado esperado.
- Los datos enviados en la solicitud.

Esta revisión permitirá identificar posibles errores en los datos de prueba, las solicitudes o las validaciones implementadas.

---

## 6. Resumen

El proyecto permite comprobar de forma automatizada el comportamiento de la API de Urban Grocers al crear kits personales, verificando tanto la aceptación de nombres válidos como el rechazo de datos no válidos.

La ejecución de las pruebas facilita la detección de errores y ayuda a confirmar que la API cumple con los comportamientos esperados.

# 

# Si alguna prueba falla, revisa el código de respuesta y el mensaje de error para identificar la diferencia entre el resultado obtenido y el esperado.


