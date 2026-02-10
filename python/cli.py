#!/usr/bin/env python3
"""CLI wrapper example — feature starter

Usage:
  python3 cli.py --name Nombre
"""
import argparse

def greet(name: str) -> str:
    return f"Hola, {name}! (desde feature/add-cli)"

def main():
    parser = argparse.ArgumentParser(description="CLI ejemplo para feature branch")
    parser.add_argument("--name", default="mundo", help="Nombre a saludar")
    args = parser.parse_args()
    print(greet(args.name))

if __name__ == "__main__":
    main()
