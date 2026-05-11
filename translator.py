import os
from transformers import MarianMTModel, MarianTokenizer

def translate_to_es():
    model_name = "Helsinki-NLP/opus-mt-en-es"
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)

    input_folder = "Data"
    # Solo procesamos los archivos que tienen el prefijo dostoevsky_ID.txt (los de inglés)
    files_en = [f for f in os.listdir(input_folder) if f.startswith('dostoevsky_') and f.endswith('.txt')]

    print(f"Iniciando traducción de {len(files_en)} obras...")

    for filename in files_en:
        file_path = os.path.join(input_folder, filename)
        output_path = os.path.join(input_folder, f"es_{filename}")
        
        if os.path.exists(output_path):
            print(f"Saltando {filename}, ya existe traducción.")
            continue

        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        # Dividir por párrafos para no saturar la memoria del modelo
        paragraphs = text.split('\n\n')
        translated_paragraphs = []

        print(f"Traduciendo {filename}...")
        for p in paragraphs:
            if p.strip():
                # Tokenizar y traducir
                inputs = tokenizer(p, return_tensors="pt", truncation=True, padding=True, max_length=512)
                translated_tokens = model.generate(**inputs)
                translated_text = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
                translated_paragraphs.append(translated_text)
            else:
                translated_paragraphs.append("")

        with open(output_path, 'w', encoding='utf-8') as f_out:
            f_out.write('\n\n'.join(translated_paragraphs))
        print(f"Completado: {output_path}")

if __name__ == "__main__":
    translate_to_es()