# Historial de cambios

## 1.2.0

- **Nuevo:** conexión con la impresora **por red**. Si tu DYMO está detrás de un **DYMO LabelWriter Print Server** (u otro servidor de impresión), ponlo en **Ajustes de impresora → Conexión → Red (print server)** con su **IP** y el **puerto 9100**. Ya no hace falta tenerla enchufada por USB a Home Assistant.
- La opción de compartir la impresora en la red queda solo para la conexión USB directa (una impresora de red ya la comparte su propio servidor).
- Este repositorio ahora **compila el complemento desde el código**; la primera instalación tarda un poco más.

## 1.1.1

- El título del diseño «etiquetado» va en Bricolage Grotesque Bold, como en el diseño (antes Figtree Black).

## 1.1.0

- Diseño «etiquetado» (`"layout": "tagged"`): una pestaña, un título grande, una línea debajo, un código en una caja y un QR, en negro sobre blanco o invertido. Para etiquetas de inventario.
- Se incluye la fuente Figtree para el diseño etiquetado.

## 1.0.0

Primera versión pública.

- Diseñador de etiquetas con vista previa en vivo, fuentes, ajuste automático del texto y división por sílabas.
- Una imagen por etiqueta: un icono de Material Design, un emoji o un QR, a izquierda, derecha, arriba o abajo del texto.
- Fechas rellenadas al imprimir y plantillas de Home Assistant en el texto y los QR.
- Plantillas, cada una publicada como botón en Home Assistant por MQTT discovery.
- Todos los tamaños de la LabelWriter 400/450, favoritos y corrección de impresión por etiqueta.
- Impresora de red opcional (CUPS con el driver de DYMO, anunciada por Bonjour/AirPrint).
- Interfaz que sigue el tema de tu Home Assistant.
