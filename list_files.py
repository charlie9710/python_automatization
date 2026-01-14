#Esto es un Script para listar archivos en una ruta

import argparse
#! /urs/bin/env python3

from pathlib import Path

parse = argparse.ArgumentParser()

parse.add_argument('--path', help = 'This is a variable to find out the paths contained in this file')

args = parse.parse_args()

if args.path:
  ruta = Path(args.path)
  archivos = [f.name for f in ruta.iterdir() if f.is_file()]
  print(archivos)