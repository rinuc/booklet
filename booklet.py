#!/usr/bin/env python3
import sys
import os
from pypdf import PdfReader, PdfWriter
from pypdf._page import PageObject

def main():
    if len(sys.argv) != 2:
        print(f"Uso: {sys.argv[0]} <file.pdf>")
        sys.exit(1)
    
    inp = sys.argv[1]
    
    if not os.path.exists(inp):
        print(f"Errore: il file '{inp}' non esiste")
        sys.exit(1)
    
    # Genera nome output: sorgente-booklet.pdf
    base, ext = os.path.splitext(inp)
    out = f"{base}-booklet{ext}"
    
    r = PdfReader(inp)
    pages = list(r.pages)
    
    # dimensioni (assumiamo tutte uguali)
    w = float(pages[0].mediabox.width)
    h = float(pages[0].mediabox.height)
    
    # padding a multiplo di 4
    n = len(pages)
    pad = (-n) % 4
    for _ in range(pad):
        pages.append(PageObject.create_blank_page(width=w, height=h))
    n = len(pages)
    
    writer = PdfWriter()
    sheets = n // 4
    
    for k in range(sheets):
        # 0-index
        front_left  = n - 1 - 2*k
        front_right = 0 + 2*k
        back_left   = 1 + 2*k
        back_right  = n - 2 - 2*k
        
        for left_i, right_i in [(front_left, front_right), (back_left, back_right)]:
            sheet = PageObject.create_blank_page(width=w*2, height=h)  # landscape spread
            sheet.merge_translated_page(pages[left_i], 0, 0)
            sheet.merge_translated_page(pages[right_i], w, 0)
            writer.add_page(sheet)
    
    with open(out, "wb") as f:
        writer.write(f)
    
    print(f"Creato: {out}  (pagine originali: {len(r.pages)}, padding: {pad}, fogli: {sheets})")

if __name__ == "__main__":
    main()
