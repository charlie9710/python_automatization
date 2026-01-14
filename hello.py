
#Esto es un script para probar los argumentos de la línea de comandos 
import argparse

#!/usr/bin/env python3
#Shebang line for linux and MacOS

parse = argparse.ArgumentParser()

parse.add_argument('--name', help = 'Create a new name')

args = parse.parse_args()

if args.name:
  print(f'Hello from the command line!: {args.name}')
