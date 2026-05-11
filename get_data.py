import os
import gutenbergpy.textget
import warnings

warnings.filterwarnings("ignore")

def download_dostoevsky_direct():
    target_folder = "Data"
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    # IDs de las obras principales de Dostoievski en inglés en Project Gutenberg
    # 600: Notes from the Underground, 2197: The Gambler, 2554: Crime and Punishment, 
    # 2638: The Idiot, 28054: The Brothers Karamazov, etc.
# Lista maestra de IDs de Dostoievski en Project Gutenberg (Inglés)
    dostoevsky_ids = [
        2197, #The Gambler
        2302, #Poor Folk
        2554, #Crime and Punishment
        2638, #The Idiot
        600, #Notes from the Underground
        8117, #The Possessed of the Devils
        8578, #The Grand Inquisitor 
        40745, #Short Stories
        57050, #Stavrogin's Confession and The Plan of The Life of a Great Sinner With Introductory and Explanatory Notes
        36034, #White nights and other stories
        37536, #The House of the Dead or Prision life in Siberia
        38241 #Uncle's dream: and the permanent husband
    ]
    
    print(f"Iniciando descarga directa de {len(dostoevsky_ids)} obras clave...")

    for book_id in dostoevsky_ids:
        try:
            print(f"Descargando ID {book_id}...")
            # Descarga directa
            raw_text = gutenbergpy.textget.get_text_by_id(book_id)
            clean_text = gutenbergpy.textget.strip_headers(raw_text)
            
            filename = os.path.join(target_folder, f"dostoevsky_{book_id}.txt")
            
            with open(filename, 'wb') as f:
                f.write(clean_text)
            print(f"Éxito: {filename}")
            
        except Exception as e:
            print(f"Error con el libro {book_id}: {e}")

if __name__ == "__main__":
    download_dostoevsky_direct()