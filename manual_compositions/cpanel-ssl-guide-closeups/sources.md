# Fuentes visuales — cPanel SSL Close-ups

Esta composición usa capturas reales publicadas por cPanel. No se recrean pantallas ni se inventan controles. Las imágenes se descargan desde los adjuntos oficiales durante el workflow de render, se valida que sean imágenes y que tengan al menos 1000 píxeles de ancho y 250 de alto (la captura del botón es una franja horizontal de 2402 × 290 píxeles) y se convierten a PNG sin redibujar el contenido.

## Capturas

- `unified-interface.png`: adjunto oficial del artículo [SSL/TLS Status page does not show](https://support.cpanel.net/hc/en-us/articles/39097235449239-SSL-TLS-Status-page-does-not-show), actualizado el 1 de abril de 2026. La captura se identifica en el artículo como tomada el 17 de marzo de 2026.
- `domain-selection.png`: adjunto oficial del artículo [Impediment: COMPLETELY_EXCLUDED](https://support.cpanel.net/hc/en-us/articles/360052304014-Impediment-COMPLETELY-EXCLUDED-This-website-is-completely-excluded-from-AutoSSL), publicado el 16 de julio de 2026. Corresponde a la selección de dominios para cPanel 134 y posteriores.
- `lets-encrypt-selection.png`: segundo adjunto oficial del mismo artículo del 16 de julio de 2026; muestra la opción Let's Encrypt. Su formato es una franja horizontal de 2402 × 290 píxeles, por eso la plantilla la encuadra por separado y no la fuerza a encajar como una captura de pantalla normal.

## Verificación de versión

La secuencia y los requisitos se contrastaron con la [documentación oficial SSL/TLS Certificates](https://docs.cpanel.net/cpanel/security/ssl-tls-certificates/), válida para cPanel 134 hasta la versión más reciente y modificada el 8 de julio de 2026. La documentación indica que el botón Let's Encrypt necesita SSL Host Installer, AutoSSL y Let's Encrypt seleccionado como proveedor AutoSSL.

Los recuadros amarillos, los acercamientos y las animaciones son elementos de edición añadidos para dirigir la atención. No forman parte de la interfaz original de cPanel.
