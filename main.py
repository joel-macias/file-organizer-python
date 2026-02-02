import os
import shutil

RUTA = input("Ingresa la ruta de la carpeta que deseas organizar: ")

EXTENSIONES = {
    "Imagenes": [".jpg", ".png", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Musica": [".mp3", ".wav"],
    "Programas": [".exe", ".msi"],
    "Comprimidos": [".zip", ".rar"]
}

for archivo in os.listdir(RUTA):
    ruta_archivo = os.path.join(RUTA, archivo)

    if os.path.isfile(ruta_archivo):
        _, extension = os.path.splitext(archivo)

        for carpeta, extensiones in EXTENSIONES.items():
            if extension.lower() in extensiones:
                ruta_carpeta = os.path.join(RUTA, carpeta)

                if not os.path.exists(ruta_carpeta):
                    os.makedirs(ruta_carpeta)

                try:
                    shutil.move(ruta_archivo, ruta_carpeta)
                except Exception as e:
                    print(f"Error moviendo {archivo}: {e}")

print("Organización completada.")