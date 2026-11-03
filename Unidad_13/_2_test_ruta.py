# # Cambia la ruta desde donde ejecutas el script
# # Y verificar si encuentra o no la carpeta data

# import os

# # Ver el directorio de trabajo actual
# print("Directorio actual (cwd):", os.getcwd())

# # Construir rutas de forma segura con os.path.join
# # Esto funciona en Windows, Mac y Linux sin cambios
# ruta = os.path.join("data", "usuarios.json")
# print("Ruta construida:", ruta)

# # Verificar si un archivo o carpeta existe
# print("¿Existe la carpeta 'data'?", os.path.exists("data"))
from pathlib import Path



# try:
#     file = open(RUTA_USUARIOS, "w", encoding="utf-8")
#     file.write("Hola desde with\n")
#     # file.close()
# except Exception as e:
#     print (e)
#     # file.close()
# finally:
#     if file is not None:
#         file.close()
#         print("Archivo cerrado correctamente")
BASE_DIR = Path(__file__).resolve().parent
RUTA_USUARIOS = BASE_DIR / "data" / "usuarios.json"

try:
    with open(RUTA_USUARIOS, "r", encoding="utf-8") as file:
        file.write("Hola desde with\n")
except Exception as e:
    print(e)
