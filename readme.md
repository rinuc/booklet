# PDF Booklet Creator

Script Python per convertire un PDF in formato booklet, pronto per la stampa fronte-retro e la rilegatura.

## Requisiti

- Python 3

## Installazione

1. Crea un ambiente virtuale:
   ```bash
   python3 -m venv venv
   ```

2. Attiva l'ambiente virtuale:
   ```bash
   source ./venv/bin/activate
   ```

3. Installa le dipendenze:
   ```bash
   pip install pypdf
   ```

## Uso

```bash
python3 booklet.py <file.pdf>
```

### Esempio

```bash
python3 booklet.py mydocument.pdf
```

Questo creerà il file `mydocument-booklet.pdf` nella stessa cartella.

## Output

Il file generato contiene le pagine riordinate e affiancate per la stampa in formato booklet. Stampa il PDF fronte-retro, piega i fogli a metà e rilegali insieme.
