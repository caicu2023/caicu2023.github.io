#!/usr/bin/env python3
"""Revisa que todos los enlaces e imágenes internos del sitio construido existan.

Uso (desde la raíz del repositorio):
    bundle exec jekyll build
    python3 scripts/revisar-enlaces.py _site

Revisa los href y src de todas las páginas HTML (sin contar los comentarios) y los url()
de las hojas de estilo. Los enlaces externos (http, mailto, etc.) no se revisan.
Termina con código 1 si encuentra algo roto, así se puede usar antes de publicar.
"""
import os
import re
import sys
import urllib.parse

EXTERNOS = ('http:', 'https:', 'mailto:', 'tel:', 'data:', 'javascript:', '//', '#')


def existe(sitio, ruta):
    """Una URL interna existe si apunta a un archivo, a una carpeta con index.html
    o a un archivo .html sin la extensión (GitHub Pages sirve las tres formas)."""
    destino = os.path.normpath(os.path.join(sitio, ruta.lstrip('/')))
    return (os.path.isfile(destino) or os.path.isfile(os.path.join(destino, 'index.html'))
            or os.path.isfile(destino + '.html'))


def referencias(archivo):
    texto = open(archivo, encoding='utf-8', errors='replace').read()
    if archivo.endswith('.css'):
        texto = re.sub(r'/\*.*?\*/', '', texto, flags=re.S)
        return re.findall(r'url\(\s*["\']?([^"\')]+)', texto)
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    return re.findall(r'(?:href|src)\s*=\s*"([^"]*)"', texto)


def revisar(sitio):
    rotos = {}
    for carpeta, _, archivos in os.walk(sitio):
        for nombre in archivos:
            if not nombre.endswith(('.html', '.css')):
                continue
            archivo = os.path.join(carpeta, nombre)
            pagina = '/' + os.path.relpath(carpeta, sitio).replace(os.sep, '/').lstrip('.') + '/'
            for url in referencias(archivo):
                url = url.strip()
                if not url or url.startswith(EXTERNOS):
                    continue
                ruta = urllib.parse.unquote(url.split('#')[0].split('?')[0])
                if not ruta:
                    continue
                if not ruta.startswith('/'):
                    ruta = urllib.parse.urljoin(pagina, ruta)
                if not existe(sitio, ruta):
                    rotos.setdefault(os.path.relpath(archivo, sitio), set()).add(url)
    return rotos


def main():
    sitio = sys.argv[1] if len(sys.argv) > 1 else '_site'
    if not os.path.isdir(sitio):
        sys.exit(f'No existe la carpeta {sitio}. Primero: bundle exec jekyll build')
    rotos = revisar(sitio)
    if not rotos:
        print(f'Sin enlaces rotos en {sitio}.')
        return
    print(f'Enlaces rotos en {sitio}:')
    for archivo in sorted(rotos):
        print(f'  {archivo}')
        for url in sorted(rotos[archivo]):
            print(f'      {url}')
    sys.exit(1)


if __name__ == '__main__':
    main()
