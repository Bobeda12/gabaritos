"""Recorta uma figura de uma página de PDF. Uso: python tools/recorte.py arquivo.pdf pagina(1..) x0 y0 x1 y1 saida.png  (frações da página)"""
import sys, fitz
f, pg, x0, y0, x1, y1, out = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:7]), sys.argv[7]
p = fitz.open(f)[pg - 1]; r = p.rect
p.get_pixmap(dpi=170, clip=fitz.Rect(r.width * x0, r.height * y0, r.width * x1, r.height * y1)).save(out)
print(out)
