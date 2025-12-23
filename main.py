"""
BEP0003 - The BitTorrent Protocol Specification
https://www.bittorrent.org/beps/bep_0003.html

Bencoding is the encoding used by BitTorrent for storing and transmitting loosely structured data. It supports four types of values:
string = length-prefixed base 10 followed by a colon and then the string. Example: 4:spam corresponds to the string "spam"
integer = represented by an 'i' followed by the number in base 10 followed by an 'e'. Example: i3e corresponds to the integer 3
list = represented by an 'l' followed by their elements (also bencoded) followed by an 'e'. Example: l4:spam4:eggse corresponds to the list ["spam", "eggs"]
dictionary = represented by a 'd' followed by a list of alternating keys and their corresponding values followed by an 'e'. Example: d3:cati3e4:spam4:eggse corresponds to the dictionary {"cat": 3, "spam": "eggs"}

metainfo files are bencoded dictionaries (d) that contain the following keys:
- announce: string - URL of the tracker
- info: dictionary - contains information about the files in the torrent
The 'info' dictionary contains:
- name: string - the name of the torrent. if multi-file, this is the directory name, if single-file, this is the file name
- pieces: string - concatenation of all 20-byte SHA1 hash values, one per piece
- piece length: integer - number of bytes per piece, almost always a power of two, most commonly 256KB
- length: integer - total size of the file(s) in bytes. if present, indicates a single-file torrent
- files: list - if present, indicates a multi-file torrent. Each element is a dictionary with:
  - length: integer - size of the file in bytes
  - path: list - list of strings representing the path components of the file
"""

import sys
from pathlib import Path


class BDecoder:
    def __init__(self, data: bytes):
        self.data = data
        self.index: int = 0

    def fueraDeRango(self):
        # si index es mayor que el largo de la data, entonces esta fuera de rango.
        return self.index >= len(self.data) # True si esta fuera de rango.
    
    def peek(self):
        # Solo muestra data de donde está
        if not self.fueraDeRango():
            return chr(self.data[self.index])
    
    def read(self):
        # Avanza en la data y muestra el caracter que existe al avanzar
        if not self.fueraDeRango():
            self.index += 1
            return chr(self.data[self.index])

def decode_int():
    pass

def decode_list():
    pass

def decode_dict():
    pass

def decode_string():
    pass

def decode(file: BDecoder):
    if not file.fueraDeRango():
        if chr(file.data[file.index]) == 'i':
            print("Es entero.")
            decode_int()
        elif chr(file.data[file.index]) == 'l':
            print("Es lista.")
            decode_list()
        elif chr(file.data[file.index]) == 'd':
            print("Es diccionario.")
            decode_dict()
        else:
            print("Es string.")
            decode_string()
    else:
        return None
    
def main(path: Path):
    try:
        with open(path, "rb") as f:
            data = f.read()
            decoder = BDecoder(data)
            print(decode(decoder))
    except FileNotFoundError:
        print("No se encontró el archivo")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

if __name__=='__main__':
    if len(sys.argv) < 2:
        print("USO: python main.py <PATH>")
        exit()
    try:
        if not sys.argv[1].lower().endswith(".torrent"):
            print("Debe ingresar un archivo .torrent válido")
            exit()
        path = Path(sys.argv[1])
        if not path.exists():
            print("Debe ingresar una ruta válida")
            exit()
        if path.is_dir():
            print("La ruta provista no es un archivo")
            exit()
        main(path)
    except Exception as e:
        print(f"An error occurred: {e}")
