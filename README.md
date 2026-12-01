# Sitio web del CAICU

Código del sitio [www.caicu.uy](https://www.caicu.uy), del Congreso Académico Interdisciplinario sobre Carnaval Uruguayo.

Es un sitio estático hecho con [Jekyll](https://jekyllrb.com/) y publicado con GitHub Pages desde la rama **`gh-pages`**. El diseño parte de la plantilla [Alpha](https://html5up.net/alpha) de HTML5 UP, adaptada a la identidad del CAICU.

## Ediciones y archivo

- La raíz del sitio tiene siempre la **edición vigente** (hoy, la de 2025).
- Las ediciones anteriores quedan como **copias estáticas** en una carpeta con el año (`2023/`). No dependen de nada de la raíz y no se editan.
- Cuando la edición nueva está lista para salir, la vigente se archiva con un comando: ver [Archivar una edición](#archivar-una-edición).

## Publicar un cambio

1. Editar los archivos (ver [Dónde está cada cosa](#dónde-está-cada-cosa)).
2. Probarlo en local (ver [Ver el sitio en local](#ver-el-sitio-en-local)) y revisar que no haya enlaces rotos:

   ```bash
   bundle exec jekyll build
   python3 scripts/revisar-enlaces.py _site
   ```

3. Hacer commit y push a `gh-pages`. GitHub Pages reconstruye el sitio en uno o dos minutos; el estado se ve en la pestaña *Actions* del repositorio (`pages build and deployment`).

El `Gemfile` usa la gema `github-pages`, la misma versión de Jekyll y de plugins con la que GitHub publica el sitio: lo que se ve en local es lo que se publica.

## Dónde está cada cosa

### Páginas de la edición vigente

| Archivo | Contenido | URL |
| --- | --- | --- |
| `index.md` | Portada: aviso destacado, presentación, fechas, sede y mapa, logos | `/` |
| `sobre-el-congreso.md` | Presentación, comités, circulares | `/sobre-el-congreso/` |
| `inscripcion.md` | Asistir, presentar trabajos, propuestas artísticas y audiovisuales | `/inscripcion/` |
| `programa.md` | Grilla del programa (una tabla HTML por día) | `/programa/` |
| `english.html` | Página en inglés. Tiene su propio HTML (no usa los layouts), pero usa la ventana de la próxima edición y los datos de `_config.yml` | `/english.html` |

### Direcciones permanentes

| Carpeta | Contenido |
| --- | --- |
| `circulares/` | PDF de las circulares y de los programas de todas las ediciones |
| `templates/` | Modelo para presentación de artículos (`.docx`, `.odt`) |
| `actas/` | Redirecciones a las actas publicadas (por ejemplo, las de 2023 en Colibrí) |
| `2023/` | Archivo de la primera edición |

Estas direcciones se compartieron en correos, PDF y redes, y las páginas archivadas las enlazan: **no se mueven ni se renombran**. Los archivos nuevos se suman con un nombre que incluya el año.

### Plantillas compartidas

| Archivo | Contenido |
| --- | --- |
| `_config.yml` | Título y descripción de la edición, correo, redes, ventana de la próxima edición sí o no, archivos que no se publican |
| `_layouts/default.html` | Portada: banner, contenido, suscripción y pie (lo usa `index.md`) |
| `_layouts/page.html` | Páginas internas (lo usan las demás páginas `.md`) |
| `_includes/head.html` | `<head>`: título, datos para buscadores y para la vista previa al compartir, estilos, Mailchimp |
| `_includes/header.html` | Cabecera con logo y menú (la usan los dos layouts) |
| `_includes/menu.html` | Menú de navegación |
| `_includes/cta.html` | Suscripción a Mailchimp, correo de contacto y redes (solo en la portada) |
| `_includes/footer.html` | Créditos |
| `_includes/scripts.html` | Scripts de la plantilla (menú desplegable y menú móvil) |
| `_includes/proxima-edicion.html` | Ventana emergente que presenta la próxima edición (portada y página en inglés) |

### Estilos

- **`assets/css/caicu.css`**: todos los estilos propios del CAICU (paleta de colores en `:root`, tablas del programa, enlaces cerrados, ventana de la próxima edición). **Los cambios de estilo van acá.**
- `assets/css/main.css`: la plantilla Alpha. Tiene algunos ajustes viejos del CAICU (colores con las variables de `caicu.css`, la imagen del banner en `#banner`), pero no se le suman cambios nuevos.
- Los nombres de las variables de color (`--azul_caicu`, `--verde_caicu`...) vienen de la paleta de 2023; hoy todos son tonos de bordó.
- El banner de la portada (y de la página en inglés) ocupa exactamente la pantalla en pantallas apaisadas (regla al final de `caicu.css`; en 2023, al final de `2023/assets/css/main.css`). La imagen es apaisada (16:9, 4000 px) y se recorta según la forma de cada pantalla: al diseñar un banner nuevo, el logo y los textos tienen que quedar dentro del 75 % central de la imagen, a lo ancho y a lo alto.
- La tipografía Montserrat se carga de dos fuentes al principio de `main.css` y las dos hacen falta: sacar cualquiera cambia el ancho del texto (el comentario ahí explica por qué).
- Algunas páginas suman estilos propios en un bloque `<style>` (por ejemplo, el color de la cabecera en `sobre-el-congreso.md` e `inscripcion.md`).

### Imágenes

- `images/`: las imágenes de la edición vigente. De los logos de apoyos hay dos versiones: el original en alta resolución y una copia más liviana terminada en `_web`, que es la que usa la página.
- `images/archivo/`: versiones de diseño del CAICU guardadas como archivo.
- `images/compartir_caicu_2025.png`: la imagen que aparece al compartir un enlace del sitio (1200 px de ancho).
- `2023/images/`: el archivo completo de imágenes de la primera edición.

Ninguna de estas imágenes se borra, aunque hoy no la use ninguna página.

### Scripts

| Archivo | Para qué |
| --- | --- |
| `scripts/revisar-enlaces.py` | Revisa que existan todos los enlaces e imágenes internos del sitio construido |
| `scripts/archivar-edicion.py` | Archiva la edición vigente en una carpeta con el año |

No se publican en el sitio.

## Enlaces internos

Para que la edición se pueda archivar sin romper nada, los enlaces siguen tres reglas:

- **Páginas e imágenes de la edición vigente:** con `relative_url`, por ejemplo `{{ '/programa/' | relative_url }}`. Vale también para `english.html` y para las páginas `.md`.
- **Direcciones permanentes** (`/circulares/`, `/templates/`, `/actas/`, `/2023/`): escritas tal cual, sin `relative_url`.
- **En el CSS:** rutas relativas al archivo CSS, por ejemplo `url("../../images/banner_caicu_2025.png")`.

## Tareas frecuentes

**Agregar una circular.** Copiar el PDF a `circulares/` y agregar un `<li>` en la sección `circulares` de `sobre-el-congreso.md`. GitHub Pages distingue mayúsculas de minúsculas: el enlace tiene que coincidir exactamente con el nombre del archivo.

**Cambiar fechas, enlace de inscripción o textos de la portada.** Editar `index.md`. Las fechas, el enlace al formulario y la sede se repiten en `inscripcion.md`, `programa.md`, `english.html` y `_config.yml` (`description` y `subdescription`, que también forman la descripción al compartir enlaces): revisar todos.

**Actualizar los comités.** Editar `sobre-el-congreso.md` y su versión en inglés en `english.html`.

**Actualizar el programa.** Editar `programa.md`. Cada día es un `<div class="dia-block">` con una tabla; cada actividad es una fila con una celda `hora-cell` (hora) y una `actividad-cell` (descripción), y las filas `tema-header` marcan el eje temático. Reemplazar también el PDF `circulares/Programa_CAICU_AAAA.pdf`.

**Cambiar los logos de apoyos.** Reemplazar el original (`images/apoyos/logos_organizan.png` o `images/apoyos/logos_apoyos.png`) y también su copia `_web`: la misma imagen exportada en PNG a unos 2000 px de ancho, con la misma proporción que el original.

**Cerrar un formulario.** Cuando cierra una inscripción o convocatoria, reemplazar el enlace `<a href="…">texto</a>` por `<span class="enlace-cerrado">texto</span>` y agregar al lado `<span class="etiqueta-cerrado">Inscripciones cerradas</span>` (o el texto que corresponda). El texto queda en gris y deja de ser un enlace.

**Ventana de la próxima edición.** La ventana emergente de la portada y de `english.html` está en `_includes/proxima-edicion.html`, con los textos en español y en inglés; la foto es `images/proxima_edicion_2027.jpg` y los estilos están al final de `assets/css/caicu.css`. Aparece una sola vez por visitante: al cerrarla, el navegador lo recuerda. Para apagarla, poner `mostrar_proxima_edicion: false` en `_config.yml`. Para presentar otra cosa, cambiar los textos y también el valor de `data-clave`, así la ven quienes cerraron la anterior.

En el código de la ventana no se usa la palabra "anuncio": en español quiere decir "publicidad", y los bloqueadores de anuncios ocultan elementos con ese nombre. Además, el script solo traba el desplazamiento de la página mientras la ventana se ve de verdad: si una extensión la oculta, la página sigue funcionando.

Los verdes y grises de la ventana (variables `--proxima_*` en `caicu.css`) son una **paleta provisoria**, armada a partir de una sola foto (el pizarrón con las fechas de 2027) solo para esta ventana. No son la paleta del CAICU ni la de la edición 2027: cuando exista la identidad gráfica de la edición, hay que reemplazarlos por los colores oficiales.

**Agregar un ítem al menú.** Editar `_includes/menu.html`, siguiendo las reglas de [Enlaces internos](#enlaces-internos). No afecta a `english.html` ni a las páginas archivadas, que tienen su propio menú.

## Archivar una edición

Se hace una vez por edición, cuando la nueva está lista para salir. Por ejemplo, para archivar 2025 al lanzar 2027:

1. Con la edición 2025 todavía en la raíz, correr:

   ```bash
   python3 scripts/archivar-edicion.py 2025
   ```

   Crea la carpeta `2025/` con copias estáticas de las páginas y solo los archivos que usan, y revisa que no haya enlaces rotos. No toca las direcciones permanentes ni los archivos anteriores, y no sobrescribe una carpeta que ya exista.
2. Revisar el archivo en local: `bundle exec jekyll serve` y abrir <http://localhost:4000/2025/>.
3. Agregar la edición archivada al menú (`_includes/menu.html`), junto a "Sitio 2023", como dirección permanente: `href="/2025/"`.
4. Reemplazar el contenido de la raíz por la edición nueva:
   - los textos de las páginas y de `english.html`
   - `title`, `description` y `subdescription` en `_config.yml`
   - el banner (`images/` y la regla `#banner` en `main.css`)
   - la imagen para compartir
   - el año del pie (`_includes/footer.html`)
   - la ventana de la próxima edición: apagarla o cambiarla
5. Revisar los enlaces (`python3 scripts/revisar-enlaces.py _site`) y hacer commit.

A partir de ahí, `2025/` es una dirección permanente y no se edita.

## Ver el sitio en local

Requisitos: Ruby 3 y Bundler.

```bash
bundle config set --local path vendor/bundle   # solo la primera vez
bundle install                                  # solo la primera vez
bundle exec jekyll serve --livereload
```

El sitio queda en <http://localhost:4000> y se recarga al guardar. Los cambios en `_config.yml` requieren reiniciar el servidor. Las carpetas `_site/`, `vendor/bundle/` y `.jekyll-cache/` se generan solas y no se suben al repositorio.

Si `jekyll serve` se corta con el error `iNotify max watches exceeded` (el sistema se quedó sin vigilancias de archivos, algo común con VS Code abierto), usar `bundle exec jekyll serve --force_polling`: revisa los cambios cada un rato en lugar de vigilar las carpetas.

## La edición 2023

`2023/` es el archivo de la primera edición, servido en `/2023/`. Son páginas HTML estáticas con sus propios estilos (`2023/assets/`), scripts e imágenes (`2023/images/`). De la raíz solo usan el ícono del sitio (`favicon.png`) y las direcciones permanentes (`/circulares/`, `/templates/`). No requieren mantenimiento.

## Créditos y licencias

- Contenidos: © CAICU, licencia [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es).
- Logo e identidad gráfica: [Victoria Calvo](https://www.behance.net/victoriaca06f9).
- Desarrollo web: [Ivan MH](https://github.com/ivanlmh).
- Plantilla: [Alpha](https://html5up.net/alpha) de HTML5 UP, licencia CC BY 3.0 (ver `LICENSE.txt`), con la adaptación a Jekyll de [Andrew Banchich](https://gitlab.com/andrewbanchich/alpha-jekyll-theme).

Contacto: [contacto@caicu.uy](mailto:contacto@caicu.uy)
