# Transcribe cualquier archivo de audio o video con Whisper.
# Uso: python transcribe.py archivo
import sys
from pathlib import Path
import whisper


def marca(segundos):
    minutos, seg = divmod(int(segundos), 60)
    return f"{minutos:02d}:{seg:02d}"


def transcribir(entrada):
    entrada = Path(entrada)
    if not entrada.is_file():
        sys.exit(f"No encuentro el archivo: {entrada}")

    model = whisper.load_model("base")
    result = model.transcribe(str(entrada))

    salida_texto = entrada.with_name(entrada.stem + ".txt")
    salida_tiempos = entrada.with_name(entrada.stem + "_tiempos.txt")

    salida_texto.write_text(result["text"].strip() + "\n", encoding="utf-8")

    with open(salida_tiempos, "w", encoding="utf-8") as f:
        for s in result["segments"]:
            f.write(f"[{marca(s['start'])} - {marca(s['end'])}] {s['text'].strip()}\n")

    print(f"Guardado: {salida_texto} y {salida_tiempos}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python transcribe.py archivo")
    transcribir(sys.argv[1])
