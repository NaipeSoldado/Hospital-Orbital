#!/usr/bin/env python3
"""Resumen de solo lectura de un archivo IFC (STEP). No modifica el archivo.

Uso: python3 -I scripts/inspect_ifc.py ruta/al/modelo.ifc
Imprime recuentos de entidades, niveles, unidades, sistemas y recintos (IfcSpace).
Los correos electrónicos se ocultan en la salida (el IFC puede contener datos personales).
"""
import collections
import hashlib
import re
import sys

EMAIL = re.compile(r'[\w.+-]+@[\w-]+(\.[\w-]+)+')


def redact(s):
    return EMAIL.sub('<correo-oculto>', s)


def main(path):
    raw = open(path, 'rb').read()
    d = raw.decode('latin-1')
    print('archivo:', path.split('/')[-1], '| bytes:', len(raw), '| sha256:', hashlib.sha256(raw).hexdigest())
    m = re.search(r"FILE_SCHEMA\(\('([^']+)'", d)
    print('esquema:', m.group(1) if m else '?')
    cnt = collections.Counter(re.findall(r'^#\d+\s*=\s*(IFC[A-Z0-9]+)\s*\(', d, re.M))
    print('entidades:', sum(cnt.values()), '| tipos:', len(cnt))
    for k in ['IFCSITE', 'IFCBUILDING', 'IFCBUILDINGSTOREY', 'IFCSPACE', 'IFCZONE', 'IFCSYSTEM',
              'IFCMAPCONVERSION', 'IFCPROJECTEDCRS', 'IFCDISTRIBUTIONPORT']:
        print(' ', k, cnt.get(k, 0))
    print(' tipos principales:', [(k, v) for k, v in cnt.most_common(40) if not k.startswith(
        ('IFCCARTESIAN', 'IFCPOLY', 'IFCFACE', 'IFCAXIS', 'IFCDIRECTION', 'IFCSHAPE', 'IFCSTYLED',
         'IFCLOCAL', 'IFCPRODUCTDEF', 'IFCREL', 'IFCPROPERTY', 'IFCQUANT', 'IFCEXTRUD', 'IFCMAPPED',
         'IFCCLASSIF', 'IFCPERSON', 'IFCORG', 'IFCSIUNIT', 'IFCMEASURE'))][:12])
    for mm in re.finditer(r"^#\d+\s*=\s*IFCBUILDINGSTOREY\('[^']*',#\d+,'([^']*)'.*?,([-\d.E+]+)\);", d, re.M):
        print('  nivel', redact(mm.group(1)), mm.group(2))
    for mm in re.finditer(r"^#\d+\s*=\s*IFCSIUNIT\(\*,\.(LENGTHUNIT)\.,([^,]*),\.([A-Z]*)\.\)", d, re.M):
        print('  unidad', mm.groups())
    print('  unidades derivadas:', re.findall(r"IFCCONVERSIONBASEDUNIT\([^']*\.(\w+UNIT)\.,'([^']*)'", d)[:4])
    sy = [x.group(1) for x in re.finditer(r"^#\d+\s*=\s*IFCSYSTEM\('[^']*',#\d+,'([^']*)'", d, re.M)]
    print('  sistemas:', len(sy), collections.Counter(re.sub(r'\s*\d+$', '', x.split(':')[0]) for x in sy).most_common(10))
    print('  recintos (IfcSpace):', cnt.get('IFCSPACE', 0))


if __name__ == '__main__':
    main(sys.argv[1])
