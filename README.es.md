[Español](README.es.md) | [English](README.en.md)

---

# TermKitCLI

Motor de acciones seguras para el terminal.

TermKitCLI es una herramienta para usuarios intensivos de CLI que quieren velocidad sin riesgo de perder informacion. Sustituye comandos peligrosos por acciones localizadas y reversibles respaldadas por un historial SQLite.

## Por que TermKitCLI

- Seguridad primero: las acciones destructivas son reversibles.
- Undo/redo para recuperar cambios.
- Papelera inteligente por proyecto.
- Shelf para apartar archivos temporalmente.
- Limpieza segura de basura de proyecto.
- Monitorizacion de comandos con diffs de salida.

## Instalacion

```bash
git clone https://github.com/yourusername/termkitcli.git
cd termkitcli
./init.sh
```

El instalador comprueba Python 3.10 o superior e instala con `pipx` si esta disponible; si no, crea `.venv`.

Instalacion manual:

```bash
pip install .
```

## Uso basico

### Trash

```bash
termkitcli trash put main.py README.old
termkitcli trash list
termkitcli undo
```

### Shelf

```bash
termkitcli shelf put screenshot.png
termkitcli shelf list
termkitcli shelf restore <id>
```

### Clean y Watch

Usa `clean` para retirar artefactos comunes de forma segura y `watch` para observar comandos largos con cambios de salida.

## Filosofia

TermKitCLI mantiene velocidad de terminal, pero anade historial, confirmaciones y recuperacion para reducir errores irreversibles.
