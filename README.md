# Sitio web del CAICU

Código del sitio [www.caicu.uy](https://www.caicu.uy), del Congreso Académico Interdisciplinario sobre Carnaval Uruguayo.

Es un sitio estático hecho con [Jekyll](https://jekyllrb.com/) y publicado con GitHub Pages desde la rama **`gh-pages`**. El diseño parte de la plantilla [Alpha](https://html5up.net/alpha) de HTML5 UP, adaptada a la identidad del CAICU.

## Publicar un cambio

1. Editar los archivos (ver [Dónde está cada cosa](#dónde-está-cada-cosa)).
2. Probar en local (recomendado, ver [Ver el sitio en local](#ver-el-sitio-en-local)).
3. Hacer commit y push a `gh-pages`. GitHub Pages reconstruye el sitio en uno o dos minutos; el estado se ve en la pestaña *Actions* del repositorio (`pages build and deployment`).

No hay un workflow propio en `.github/`, así que GitHub Pages construye con su Jekyll estándar (gema `github-pages`, Jekyll 3.x) y no con la versión del `Gemfile` (Jekyll 4.3). Hoy el sitio no usa nada que cambie entre ambas, pero hay que tenerlo en cuenta antes de agregar plugins.

## Dónde está cada cosa

### Páginas

| Archivo | Contenido | URL |
| --- | --- | --- |
| `index.md` | Portada: aviso destacado, presentación, fechas, sede y mapa, logos | `/` |
| `sobre-el-congreso.md` | Presentación, comités, circulares | `/sobre-el-congreso/` |
| `inscripcion.md` | Asistir, presentar trabajos, propuestas artísticas y audiovisuales | `/inscripcion/` |
| `programa.md` | Grilla del programa 2025 (una tabla HTML por día) | `/programa/` |
| `english.html` | Página en inglés. HTML independiente: no usa layouts, solo el include del anuncio | `/english` |
| `actas/2023.html` | Redirección a las actas 2023 en Colibrí | `/actas/2023` |
| `circulares/` | PDF de las circulares y del programa | `/circulares/…` |
| `templates/` | Modelo para presentación de artículos (`.docx`, `.odt`) | `/templates/…` |
| `images/` | Logo, banner y logos de apoyos | `/images/…` |
| `2023/` | Copia congelada del sitio de la primera edición | `/2023/` |

### Plantillas compartidas

| Archivo | Contenido |
| --- | --- |
| `_config.yml` | Título, descripción, URL y correo del sitio |
| `_layouts/default.html` | Portada con banner (lo usa `index.md`) |
| `_layouts/page.html` | Páginas internas (lo usan las demás páginas `.md`) |
| `_layouts/2023.html` | Portada archivada de 2023 (lo usa `2023/index.md`) |
| `_includes/menu.html` | Menú de navegación |
| `_includes/cta.html` | Suscripción a Mailchimp, correo de contacto y redes (solo en la portada) |
| `_includes/footer.html` | Créditos y scripts |
| `_includes/head.html` | `<head>` de las páginas, incluye el script de Mailchimp |
| `_includes/header.html` | Cabecera y banner de la portada |
| `_includes/anuncio.html` | Ventana emergente que anuncia la próxima edición (portada y página en inglés) |

### Estilos

La hoja de estilos en uso es **`assets/css/main.css`**, editada a mano. Las reglas propias del CAICU están al final, desde el comentario `/* Style defined for CAICU */`: paleta de colores (variables `--*_caicu` en `:root`), banner, tablas del programa, etc.

La carpeta `_sass/` es el código fuente original de la plantilla y **no se compila**: editarla no cambia nada en el sitio.

Algunas páginas suman estilos propios en un bloque `<style>` (por ejemplo, el color de la cabecera en `sobre-el-congreso.md` e `inscripcion.md`).

## Tareas frecuentes

**Agregar una circular.** Copiar el PDF a `circulares/` y agregar un `<li>` en la sección `circulares` de `sobre-el-congreso.md`. GitHub Pages distingue mayúsculas de minúsculas: el enlace tiene que coincidir exactamente con el nombre del archivo.

**Cambiar fechas, enlace de inscripción o textos de la portada.** Editar `index.md`. Las fechas, el enlace al formulario y la sede se repiten en `inscripcion.md`, `programa.md`, `english.html` y `_config.yml` (`subdescription`): revisar todos.

**Actualizar los comités.** Editar `sobre-el-congreso.md` y su versión en inglés en `english.html`.

**Actualizar el programa.** Editar `programa.md`. Cada día es un `<div class="dia-block">` con una tabla; cada actividad es una fila con una celda `hora-cell` (hora) y una `actividad-cell` (descripción), y las filas `tema-header` marcan el eje temático. Reemplazar también el PDF `circulares/Programa_CAICU_AAAA.pdf`.

**Cambiar los logos de apoyos.** Reemplazar `images/apoyos/logos_organizan.png` o `images/apoyos/logos_apoyos.png` con el mismo nombre. Exportar a 2000 px de ancho como máximo: son imágenes para pantalla, no para imprenta.

**Cerrar un formulario.** Cuando cierra una inscripción o convocatoria, reemplazar el enlace `<a href="…">texto</a>` por `<span class="enlace-cerrado">texto</span>` y agregar al lado `<span class="etiqueta-cerrado">Inscripciones cerradas</span>` (o el texto que corresponda). El texto queda en gris y deja de ser un enlace.

**Anuncio de la próxima edición.** La ventana emergente de la portada y de `english.html` está en `_includes/anuncio.html`, con los textos en español y en inglés; la foto es `images/anuncio_caicu_2027.jpg` y los estilos están al final de `assets/css/main.css`. Aparece una sola vez por visitante: al cerrarla, el navegador lo recuerda. Para apagarla, poner `mostrar_anuncio: false` en `_config.yml`. Para anunciar otra cosa, cambiar los textos y también el valor de `data-clave`, así la ven quienes cerraron la anterior.

Los verdes y grises del anuncio (variables `--anuncio_*` en `main.css`) son una **paleta provisoria**, armada a partir de una sola foto (el pizarrón con las fechas de 2027) solo para este anuncio. No son la paleta del CAICU ni la de la edición 2027: cuando exista la identidad gráfica de la edición, hay que reemplazarlos por los colores oficiales.

**Agregar un ítem al menú.** Editar `_includes/menu.html`. No afecta a `english.html` ni a las páginas de `2023/`, que tienen su propio menú.

## Ver el sitio en local

Requisitos: Ruby 3 y Bundler.

```bash
bundle config set --local path vendor/bundle   # solo la primera vez
bundle install                                  # solo la primera vez
bundle exec jekyll serve --livereload
```

El sitio queda en <http://localhost:4000> y se recarga al guardar. Los cambios en `_config.yml` requieren reiniciar el servidor. Las carpetas `_site/`, `vendor/bundle/` y `.jekyll-cache/` se generan solas y no se suben al repositorio.

## La edición 2023

`2023/` es una copia del sitio de la primera edición, servida en `/2023/`. Casi todas sus páginas son HTML independiente, con estilos (`2023/assets/`) e imágenes (`2023/images/`) propios; solo la portada (`2023/index.md`) usa un layout de la raíz (`_layouts/2023.html`) y el logo de `images/logo/`. No requiere mantenimiento más allá de corregir enlaces rotos.

Jekyll ignora todo lo que empieza con `_` dentro de `2023/` (`_config.yml`, `_layouts/`, `_includes/`, `_sass/`): son restos de la copia y no tienen efecto.

## Créditos y licencias

- Contenidos: © CAICU, licencia [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es).
- Logo e identidad gráfica: [Victoria Calvo](https://www.behance.net/victoriaca06f9).
- Desarrollo web: [Ivan MH](https://github.com/ivanlmh).
- Plantilla: [Alpha](https://html5up.net/alpha) de HTML5 UP, licencia CC BY 3.0 (ver `LICENSE.txt`), con la adaptación a Jekyll de [Andrew Banchich](https://gitlab.com/andrewbanchich/alpha-jekyll-theme).

Contacto: [contacto@caicu.uy](mailto:contacto@caicu.uy)
