# Sabillón 3D — diseños 3D de teléfonos

**© 2026 Andrés Sabillón.** Modelos 3D de 55 teléfonos iPhone y Samsung Galaxy (2022 en adelante), diseñados por Andrés Sabillón en Blender con las medidas reales que publica cada fabricante (alto, ancho y grosor) y la disposición de cámaras de las fotos reales de cada equipo.

<img src="vistas/iphone-18-pro-max-dorso.webp" width="240"> <img src="vistas/galaxy-s25-ultra-dorso.webp" width="240"> <img src="vistas/iphone-duo-dorso.webp" width="240">

## Qué trae

- `modelos/`: un archivo `.glb` por teléfono (glTF 2.0, geometría comprimida con meshopt y texturas WebP). Incluye las sombras de contacto horneadas, los lentes con su vidrio y su óptica, el flash, los botones con sus medidas reales, el puerto USB-C con sus contactos, las rejillas, las juntas del vidrio y la cámara frontal. Se abre en three.js, Blender, Unity, Unreal o cualquier visor glTF.
- `vistas/`: el dorso y el frente de cada modelo, renderizados con trazado de rayos (Cycles).
- `fuente/`: el generador en Python para Blender (`fabrica.py`), los parámetros de cada teléfono (`modelos.py`) y el render de las vistas (`foto.py`).

Los materiales del cuerpo se llaman `Cuerpo`, `Marco`, `Isla`, `Anillo`, `Antena` y `Vidrio`, así que se pueden pintar de cualquier color en tiempo real. `modelos.py` trae el tono de cada color oficial, modelo por modelo.

Para regenerarlos: `pip install bpy` y después `python3 fuente/fabrica.py salida/`.

## Licencia y derechos de autor

**Sabillón 3D · © 2026 Andrés Sabillón.** Todos los diseños, las imágenes y el código se publican con licencia [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). Podés usarlos, modificarlos y compartirlos, incluso en proyectos comerciales, con una sola condición: dar el crédito a su autor.

Al usarlos tenés que poner, de forma visible, este crédito:

> Modelo 3D: Sabillón 3D, © 2026 Andrés Sabillón, CC BY 4.0

También tenés que enlazar la licencia e indicar si hiciste cambios.

Son representaciones hechas a mano, no modelos oficiales. iPhone es marca de Apple Inc. y Galaxy es marca de Samsung Electronics. Este proyecto no está asociado con ellas y los modelos no incluyen sus logotipos.

## Los 55 modelos

| Teléfono | Archivo | Vistas |
| --- | --- | --- |
| iPhone 18 Pro Max | [`iphone-18-pro-max.glb`](modelos/iphone-18-pro-max.glb) | <img src="vistas/iphone-18-pro-max-dorso.webp" width="110"> <img src="vistas/iphone-18-pro-max-frente.webp" width="110"> |
| iPhone 18 Pro | [`iphone-18-pro.glb`](modelos/iphone-18-pro.glb) | <img src="vistas/iphone-18-pro-dorso.webp" width="110"> <img src="vistas/iphone-18-pro-frente.webp" width="110"> |
| iPhone Duo | [`iphone-duo.glb`](modelos/iphone-duo.glb) | <img src="vistas/iphone-duo-dorso.webp" width="110"> <img src="vistas/iphone-duo-frente.webp" width="110"> |
| iPhone 17e | [`iphone-17e.glb`](modelos/iphone-17e.glb) | <img src="vistas/iphone-17e-dorso.webp" width="110"> <img src="vistas/iphone-17e-frente.webp" width="110"> |
| iPhone 17 Pro Max | [`iphone-17-pro-max.glb`](modelos/iphone-17-pro-max.glb) | <img src="vistas/iphone-17-pro-max-dorso.webp" width="110"> <img src="vistas/iphone-17-pro-max-frente.webp" width="110"> |
| iPhone 17 Pro | [`iphone-17-pro.glb`](modelos/iphone-17-pro.glb) | <img src="vistas/iphone-17-pro-dorso.webp" width="110"> <img src="vistas/iphone-17-pro-frente.webp" width="110"> |
| iPhone 17 | [`iphone-17.glb`](modelos/iphone-17.glb) | <img src="vistas/iphone-17-dorso.webp" width="110"> <img src="vistas/iphone-17-frente.webp" width="110"> |
| iPhone Air | [`iphone-air.glb`](modelos/iphone-air.glb) | <img src="vistas/iphone-air-dorso.webp" width="110"> <img src="vistas/iphone-air-frente.webp" width="110"> |
| iPhone 16e | [`iphone-16e.glb`](modelos/iphone-16e.glb) | <img src="vistas/iphone-16e-dorso.webp" width="110"> <img src="vistas/iphone-16e-frente.webp" width="110"> |
| iPhone 16 Pro Max | [`iphone-16-pro-max.glb`](modelos/iphone-16-pro-max.glb) | <img src="vistas/iphone-16-pro-max-dorso.webp" width="110"> <img src="vistas/iphone-16-pro-max-frente.webp" width="110"> |
| iPhone 16 Pro | [`iphone-16-pro.glb`](modelos/iphone-16-pro.glb) | <img src="vistas/iphone-16-pro-dorso.webp" width="110"> <img src="vistas/iphone-16-pro-frente.webp" width="110"> |
| iPhone 16 Plus | [`iphone-16-plus.glb`](modelos/iphone-16-plus.glb) | <img src="vistas/iphone-16-plus-dorso.webp" width="110"> <img src="vistas/iphone-16-plus-frente.webp" width="110"> |
| iPhone 16 | [`iphone-16.glb`](modelos/iphone-16.glb) | <img src="vistas/iphone-16-dorso.webp" width="110"> <img src="vistas/iphone-16-frente.webp" width="110"> |
| iPhone 15 Pro Max | [`iphone-15-pro-max.glb`](modelos/iphone-15-pro-max.glb) | <img src="vistas/iphone-15-pro-max-dorso.webp" width="110"> <img src="vistas/iphone-15-pro-max-frente.webp" width="110"> |
| iPhone 15 Pro | [`iphone-15-pro.glb`](modelos/iphone-15-pro.glb) | <img src="vistas/iphone-15-pro-dorso.webp" width="110"> <img src="vistas/iphone-15-pro-frente.webp" width="110"> |
| iPhone 15 Plus | [`iphone-15-plus.glb`](modelos/iphone-15-plus.glb) | <img src="vistas/iphone-15-plus-dorso.webp" width="110"> <img src="vistas/iphone-15-plus-frente.webp" width="110"> |
| iPhone 15 | [`iphone-15.glb`](modelos/iphone-15.glb) | <img src="vistas/iphone-15-dorso.webp" width="110"> <img src="vistas/iphone-15-frente.webp" width="110"> |
| iPhone 14 Pro Max | [`iphone-14-pro-max.glb`](modelos/iphone-14-pro-max.glb) | <img src="vistas/iphone-14-pro-max-dorso.webp" width="110"> <img src="vistas/iphone-14-pro-max-frente.webp" width="110"> |
| iPhone 14 Pro | [`iphone-14-pro.glb`](modelos/iphone-14-pro.glb) | <img src="vistas/iphone-14-pro-dorso.webp" width="110"> <img src="vistas/iphone-14-pro-frente.webp" width="110"> |
| iPhone 14 Plus | [`iphone-14-plus.glb`](modelos/iphone-14-plus.glb) | <img src="vistas/iphone-14-plus-dorso.webp" width="110"> <img src="vistas/iphone-14-plus-frente.webp" width="110"> |
| iPhone 14 | [`iphone-14.glb`](modelos/iphone-14.glb) | <img src="vistas/iphone-14-dorso.webp" width="110"> <img src="vistas/iphone-14-frente.webp" width="110"> |
| iPhone SE (3.ª generación) | [`iphone-se-3-a-generacion.glb`](modelos/iphone-se-3-a-generacion.glb) | <img src="vistas/iphone-se-3-a-generacion-dorso.webp" width="110"> <img src="vistas/iphone-se-3-a-generacion-frente.webp" width="110"> |
| Galaxy S26 Ultra | [`galaxy-s26-ultra.glb`](modelos/galaxy-s26-ultra.glb) | <img src="vistas/galaxy-s26-ultra-dorso.webp" width="110"> <img src="vistas/galaxy-s26-ultra-frente.webp" width="110"> |
| Galaxy S26+ | [`galaxy-s26-plus.glb`](modelos/galaxy-s26-plus.glb) | <img src="vistas/galaxy-s26-plus-dorso.webp" width="110"> <img src="vistas/galaxy-s26-plus-frente.webp" width="110"> |
| Galaxy S26 | [`galaxy-s26.glb`](modelos/galaxy-s26.glb) | <img src="vistas/galaxy-s26-dorso.webp" width="110"> <img src="vistas/galaxy-s26-frente.webp" width="110"> |
| Galaxy S26 FE | [`galaxy-s26-fe.glb`](modelos/galaxy-s26-fe.glb) | <img src="vistas/galaxy-s26-fe-dorso.webp" width="110"> <img src="vistas/galaxy-s26-fe-frente.webp" width="110"> |
| Galaxy S25 Ultra | [`galaxy-s25-ultra.glb`](modelos/galaxy-s25-ultra.glb) | <img src="vistas/galaxy-s25-ultra-dorso.webp" width="110"> <img src="vistas/galaxy-s25-ultra-frente.webp" width="110"> |
| Galaxy S25 Edge | [`galaxy-s25-edge.glb`](modelos/galaxy-s25-edge.glb) | <img src="vistas/galaxy-s25-edge-dorso.webp" width="110"> <img src="vistas/galaxy-s25-edge-frente.webp" width="110"> |
| Galaxy S25+ | [`galaxy-s25-plus.glb`](modelos/galaxy-s25-plus.glb) | <img src="vistas/galaxy-s25-plus-dorso.webp" width="110"> <img src="vistas/galaxy-s25-plus-frente.webp" width="110"> |
| Galaxy S25 | [`galaxy-s25.glb`](modelos/galaxy-s25.glb) | <img src="vistas/galaxy-s25-dorso.webp" width="110"> <img src="vistas/galaxy-s25-frente.webp" width="110"> |
| Galaxy S25 FE | [`galaxy-s25-fe.glb`](modelos/galaxy-s25-fe.glb) | <img src="vistas/galaxy-s25-fe-dorso.webp" width="110"> <img src="vistas/galaxy-s25-fe-frente.webp" width="110"> |
| Galaxy S24 Ultra | [`galaxy-s24-ultra.glb`](modelos/galaxy-s24-ultra.glb) | <img src="vistas/galaxy-s24-ultra-dorso.webp" width="110"> <img src="vistas/galaxy-s24-ultra-frente.webp" width="110"> |
| Galaxy S24+ | [`galaxy-s24-plus.glb`](modelos/galaxy-s24-plus.glb) | <img src="vistas/galaxy-s24-plus-dorso.webp" width="110"> <img src="vistas/galaxy-s24-plus-frente.webp" width="110"> |
| Galaxy S24 | [`galaxy-s24.glb`](modelos/galaxy-s24.glb) | <img src="vistas/galaxy-s24-dorso.webp" width="110"> <img src="vistas/galaxy-s24-frente.webp" width="110"> |
| Galaxy S24 FE | [`galaxy-s24-fe.glb`](modelos/galaxy-s24-fe.glb) | <img src="vistas/galaxy-s24-fe-dorso.webp" width="110"> <img src="vistas/galaxy-s24-fe-frente.webp" width="110"> |
| Galaxy S23 Ultra | [`galaxy-s23-ultra.glb`](modelos/galaxy-s23-ultra.glb) | <img src="vistas/galaxy-s23-ultra-dorso.webp" width="110"> <img src="vistas/galaxy-s23-ultra-frente.webp" width="110"> |
| Galaxy S23+ | [`galaxy-s23-plus.glb`](modelos/galaxy-s23-plus.glb) | <img src="vistas/galaxy-s23-plus-dorso.webp" width="110"> <img src="vistas/galaxy-s23-plus-frente.webp" width="110"> |
| Galaxy S23 | [`galaxy-s23.glb`](modelos/galaxy-s23.glb) | <img src="vistas/galaxy-s23-dorso.webp" width="110"> <img src="vistas/galaxy-s23-frente.webp" width="110"> |
| Galaxy S23 FE | [`galaxy-s23-fe.glb`](modelos/galaxy-s23-fe.glb) | <img src="vistas/galaxy-s23-fe-dorso.webp" width="110"> <img src="vistas/galaxy-s23-fe-frente.webp" width="110"> |
| Galaxy S22 Ultra | [`galaxy-s22-ultra.glb`](modelos/galaxy-s22-ultra.glb) | <img src="vistas/galaxy-s22-ultra-dorso.webp" width="110"> <img src="vistas/galaxy-s22-ultra-frente.webp" width="110"> |
| Galaxy S22+ | [`galaxy-s22-plus.glb`](modelos/galaxy-s22-plus.glb) | <img src="vistas/galaxy-s22-plus-dorso.webp" width="110"> <img src="vistas/galaxy-s22-plus-frente.webp" width="110"> |
| Galaxy S22 | [`galaxy-s22.glb`](modelos/galaxy-s22.glb) | <img src="vistas/galaxy-s22-dorso.webp" width="110"> <img src="vistas/galaxy-s22-frente.webp" width="110"> |
| Galaxy S21 FE | [`galaxy-s21-fe.glb`](modelos/galaxy-s21-fe.glb) | <img src="vistas/galaxy-s21-fe-dorso.webp" width="110"> <img src="vistas/galaxy-s21-fe-frente.webp" width="110"> |
| Galaxy A57 5G | [`galaxy-a57-5g.glb`](modelos/galaxy-a57-5g.glb) | <img src="vistas/galaxy-a57-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a57-5g-frente.webp" width="110"> |
| Galaxy A37 5G | [`galaxy-a37-5g.glb`](modelos/galaxy-a37-5g.glb) | <img src="vistas/galaxy-a37-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a37-5g-frente.webp" width="110"> |
| Galaxy A27 5G | [`galaxy-a27-5g.glb`](modelos/galaxy-a27-5g.glb) | <img src="vistas/galaxy-a27-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a27-5g-frente.webp" width="110"> |
| Galaxy A18 LTE | [`galaxy-a18-lte.glb`](modelos/galaxy-a18-lte.glb) | <img src="vistas/galaxy-a18-lte-dorso.webp" width="110"> <img src="vistas/galaxy-a18-lte-frente.webp" width="110"> |
| Galaxy A17 LTE | [`galaxy-a17-lte.glb`](modelos/galaxy-a17-lte.glb) | <img src="vistas/galaxy-a17-lte-dorso.webp" width="110"> <img src="vistas/galaxy-a17-lte-frente.webp" width="110"> |
| Galaxy A08 LTE | [`galaxy-a08-lte.glb`](modelos/galaxy-a08-lte.glb) | <img src="vistas/galaxy-a08-lte-dorso.webp" width="110"> <img src="vistas/galaxy-a08-lte-frente.webp" width="110"> |
| Galaxy A07s LTE | [`galaxy-a07s-lte.glb`](modelos/galaxy-a07s-lte.glb) | <img src="vistas/galaxy-a07s-lte-dorso.webp" width="110"> <img src="vistas/galaxy-a07s-lte-frente.webp" width="110"> |
| Galaxy A07 | [`galaxy-a07.glb`](modelos/galaxy-a07.glb) | <img src="vistas/galaxy-a07-dorso.webp" width="110"> <img src="vistas/galaxy-a07-frente.webp" width="110"> |
| Galaxy A36 5G | [`galaxy-a36-5g.glb`](modelos/galaxy-a36-5g.glb) | <img src="vistas/galaxy-a36-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a36-5g-frente.webp" width="110"> |
| Galaxy A26 5G | [`galaxy-a26-5g.glb`](modelos/galaxy-a26-5g.glb) | <img src="vistas/galaxy-a26-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a26-5g-frente.webp" width="110"> |
| Galaxy A35 5G | [`galaxy-a35-5g.glb`](modelos/galaxy-a35-5g.glb) | <img src="vistas/galaxy-a35-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a35-5g-frente.webp" width="110"> |
| Galaxy A53 5G | [`galaxy-a53-5g.glb`](modelos/galaxy-a53-5g.glb) | <img src="vistas/galaxy-a53-5g-dorso.webp" width="110"> <img src="vistas/galaxy-a53-5g-frente.webp" width="110"> |
