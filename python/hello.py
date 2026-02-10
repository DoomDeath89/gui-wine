#!/usr/bin/env python3

import argparse

def main():
    parser = argparse.ArgumentParser(description="Ejemplo simple en Python")
    parser.add_argument("--name", default="mundo", help="Nombre a saludar")
    args = parser.parse_args()
    print(f"Hola, {args.name}!")

if __name__ == "__main__":
    main()
