#!/usr/bin/env python3
"""Archiva la edición vigente como copia estática en la carpeta AAAA/.

Se usa una vez por edición, cuando la edición nueva está lista para salir. Desde la raíz
del repositorio, con la edición que se va a archivar todavía en la raíz:

    python3 scripts/archivar-edicion.py 2025

Qué hace:
  1. Construye el sitio con baseurl /AAAA y la ventana emergente apagada, así todas las
     páginas y recursos de la edición quedan apuntando a /AAAA/...
  2. Copia a AAAA/ las páginas de la edición y solo los archivos que esas páginas usan
     (estilos, scripts, tipografías, imágenes). No copia las direcciones permanentes
     (circulares/, templates/, actas/) ni las ediciones ya archivadas (2023/...): las
     páginas archivadas las siguen enlazando en la raíz, por eso nunca se mueven.
  3. Construye el sitio completo con el archivo nuevo y revisa que no haya enlaces rotos.

No toca nada más del repositorio. Al final imprime los pasos que quedan por hacer a mano.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERMANENTES = {'circulares', 'templates', 'actas'}
EXTERNOS = ('http:', 'https:', 'mailto:', 'tel:', 'data:', 'javascript:', '//', '#')


def construir(destino, config_extra=None):
    configs = '_config.yml' + (',' + config_extra if config_extra else '')
    r = subprocess.run(['bundle', 'exec', 'jekyll', 'build', '-q', '--config', configs, '-d', destino],
                       cwd=REPO, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit('Falló la construcción del sitio:\n' + r.stdout + r.stderr)


def es_archivo_de_edicion(ruta):
    primera = ruta.split('/')[0]
    return primera not in PERMANENTES and not re.fullmatch(r'\d{4}', primera)


def referencias(texto, es_css):
    if es_css:
        texto = re.sub(r'/\*.*?\*/', '', texto, flags=re.S)
        return re.findall(r'url\(\s*["\']?([^"\')]+)', texto)
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    return re.findall(r'(?:href|src)\s*=\s*"([^"]*)"', texto)


def a_archivo(sitio, ruta):
    """Convierte una ruta del sitio (sin la base) en el archivo construido que la sirve."""
    candidatos = [ruta, ruta.rstrip('/') + '/index.html', ruta + '.html'] if ruta else ['index.html']
    for c in candidatos:
        if os.path.isfile(os.path.join(sitio, c)):
            return c
    return None


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r'\d{4}', sys.argv[1]):
        sys.exit('Uso: python3 scripts/archivar-edicion.py AAAA   (por ejemplo 2025)')
    anio = sys.argv[1]
    base = '/' + anio
    carpeta = os.path.join(REPO, anio)
    if os.path.exists(carpeta) and os.listdir(carpeta):
        sys.exit(f'La carpeta {anio}/ ya existe y no está vacía. No se sobrescribe un archivo.')

    tmp = tempfile.mkdtemp(prefix='archivo-caicu-')
    try:
        config = os.path.join(tmp, 'archivo.yml')
        open(config, 'w').write(f'baseurl: "{base}"\nmostrar_proxima_edicion: false\n')
        sitio = os.path.join(tmp, 'sitio')
        print(f'1. Construyendo la edición vigente con base {base}/ ...')
        construir(sitio, config)

        # Páginas de la edición: todo el HTML que no es dirección permanente ni archivo anterior
        paginas = []
        for raiz, _, archivos in os.walk(sitio):
            for nombre in archivos:
                ruta = os.path.relpath(os.path.join(raiz, nombre), sitio).replace(os.sep, '/')
                if nombre.endswith('.html') and es_archivo_de_edicion(ruta):
                    paginas.append(ruta)

        # Seguir las referencias de las páginas y de sus hojas de estilo
        copiar, pendientes, en_la_raiz, faltan = set(paginas), list(paginas), set(), set()
        while pendientes:
            ruta = pendientes.pop()
            es_css = ruta.endswith('.css')
            texto = open(os.path.join(sitio, ruta), encoding='utf-8', errors='replace').read()
            url_actual = base + '/' + ruta
            for url in referencias(texto, es_css):
                url = url.strip()
                if not url or url.startswith(EXTERNOS):
                    continue
                url = urllib.parse.unquote(url.split('#')[0].split('?')[0])
                if not url:
                    continue
                absoluta = url if url.startswith('/') else urllib.parse.urljoin(url_actual, url)
                if absoluta != base and not absoluta.startswith(base + '/'):
                    en_la_raiz.add(absoluta)
                    continue
                archivo = a_archivo(sitio, absoluta[len(base) + 1:])
                if archivo is None:
                    faltan.add(absoluta)
                elif archivo not in copiar:
                    copiar.add(archivo)
                    if archivo.endswith(('.css', '.html')):
                        pendientes.append(archivo)

        print(f'2. Copiando {len(copiar)} archivos a {anio}/ ({len(paginas)} páginas) ...')
        for ruta in sorted(copiar):
            destino = os.path.join(carpeta, ruta)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            shutil.copy2(os.path.join(sitio, ruta), destino)
        for ruta in sorted(paginas):
            print(f'     /{anio}/{ruta}')

        print('3. Revisando el sitio completo con el archivo nuevo ...')
        completo = os.path.join(tmp, 'completo')
        construir(completo)
        revision = subprocess.run([sys.executable, os.path.join(REPO, 'scripts', 'revisar-enlaces.py'), completo],
                                  capture_output=True, text=True)
        print('   ' + revision.stdout.strip().replace(completo, '_site').replace('\n', '\n   '))
        if faltan:
            print('   Referencias a archivos que no existen en la edición:', ', '.join(sorted(faltan)))
        if en_la_raiz:
            permanentes = sorted(u for u in en_la_raiz if not es_archivo_de_edicion(u.lstrip('/')))
            otras = sorted(set(en_la_raiz) - set(permanentes))
            print(f'   Las páginas archivadas enlazan {len(permanentes)} direcciones permanentes de la raíz '
                  '(circulares, actas, ediciones anteriores): no moverlas.')
            if otras:
                print('   Atención, enlaces a la raíz que no son permanentes:', ', '.join(otras))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"""
Listo. Falta, a mano:
  a. Revisar el archivo en local: bundle exec jekyll serve  y abrir http://localhost:4000/{anio}/
  b. Agregar la edición {anio} al menú (_includes/menu.html), junto a "Sitio 2023".
  c. Reemplazar el contenido de la raíz por la edición nueva (páginas, _config.yml, banner).
  d. Revisar enlaces (python3 scripts/revisar-enlaces.py _site) y hacer commit.""")


if __name__ == '__main__':
    main()
