# Historial de cambios

## 1.4.1

- **Corregido:** el logo se veía muy pequeño en la página **Información**. Ahora es alargado, y debajo aparece grande, a todo el ancho.
- El icono y el logo salen también en la pantalla de Label Studio y en sus ajustes.
- La documentación está también en inglés, francés, italiano, alemán y portugués.

## 1.4.0

- **Nuevo: la pantalla está en español.** Sigue el idioma de tu usuario de Home Assistant; en cualquier otro idioma se ve en inglés.
- También los nombres de las etiquetas y los mensajes de error. El buscador de etiquetas entiende los dos idiomas.
- **División de palabras en español**, elegida por defecto si usas Home Assistant en español. Las plantillas guardadas conservan la suya.
- Icono y logo nuevos.

## 1.3.0

- **Corregido:** la pantalla del complemento usaba siempre el puerto 8099 y chocaba con otros complementos. Ahora Home Assistant le asigna uno libre. No hay que configurar nada.
- **Nuevo:** opción **Puerto de la impresora compartida** (`share_port`) en la pestaña **Configuración**, para cambiar el 631 si ya está ocupado.
- Si ese puerto está ocupado, los ajustes lo dicen claramente.
- La pestaña **Configuración** está ahora en español.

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
