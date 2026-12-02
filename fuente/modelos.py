"""Sabillón 3D · © 2026 Andrés Sabillón · CC BY 4.0

Parámetros de cada teléfono. Medidas reales del fabricante (alto, ancho, grosor en mm);
la disposición de cámaras sigue las fotos reales de referencia. Colores: tonos aproximados de cada acabado."""

COLORES = {
    # iPhone
    "Black": "2a2b2e", "White": "eceae6", "Silver": "c9cbce", "Glacier": "bccbd3", "Burgundy": "3d1519",
    "Night Sky": "2b2d36", "Star White": "e9e6df", "Soft Pink": "ebd3d3", "Cosmic Orange": "c4602a", "Deep Blue": "2c3a55",
    "Mist Blue": "a9bccd", "Sage": "a7b29a", "Lavender": "c3b6d6", "Space Black": "2a2a2c", "Cloud White": "efeeea",
    "Light Gold": "e3d4b8", "Sky Blue": "b8cfe0", "Black Titanium": "3a3a3c", "White Titanium": "e1dfda",
    "Natural Titanium": "bab3a8", "Desert Titanium": "c4ab92", "Blue Titanium": "3e4655", "Pink": "efc6cf",
    "Teal": "9cc6c2", "Ultramarine": "7a86d8", "Blue": "c5d6e2", "Green": "cfdcc8", "Yellow": "f0e3a8",
    "Gold": "e9dcc2", "Deep Purple": "4f4458", "Midnight": "23272e", "Starlight": "ece4d8", "(PRODUCT)RED": "b3182a",
    "Purple": "d6cbe2",
    # Samsung
    "Cobalt Violet": "5a4f86", "Graphite": "3a3b3e", "Blueberry": "33405f", "Pistachio": "c7d6b9",
    "Titanium Silverblue": "8f9cad", "Titanium Black": "2e2f31", "Titanium Whitesilver": "dcdcdc", "Titanium Gray": "8b8b8a",
    "Titanium Icyblue": "b4c6d3", "Titanium Silver": "c6c7c8", "Titanium Jetblack": "26272a", "Icyblue": "c3d3de",
    "Mint": "c6e1d3", "Navy": "2d3447", "Silver Shadow": "b9bbbe", "Jetblack": "262729", "Titanium Grey": "8b8b8a",
    "Titanium Violet": "8a7f99", "Titanium Yellow": "dcd2a4", "Onyx Black": "28292b", "Marble Grey": "c9c8c4",
    "Amber Yellow": "e7d58f", "Gray": "8e8f91", "Phantom Black": "2a2b2f", "Cream": "e9e1cf", "Phantom White": "e9e8e4",
    "Pink Gold": "e7cdbf", "Olive": "8f9472", "Awesome Lilac": "c7b8d9", "Awesome Icyblue": "c0d2df",
    "Awesome Navy Blue": "2f3a52", "Awesome Gray": "8d8f93", "Awesome Graygreen": "9aa59b", "Awesome Lavender": "c2b4d6",
    "Awesome Charcoal": "36383b", "Awesome White": "e8e8e6", "Light Green": "cfe2c9", "Light Pink": "edcfd3",
    "Light Blue": "c4d8e6", "Light Violet": "cbc0de", "Dark Green": "3d4a40", "Awesome Lime": "d9e3a6", "Awesome Black": "2b2c2f",
    "Peach Pink": "efcdc0", "Awesome Iceblue": "c0d3e0", "Awesome Lemon": "ece5a8", "Awesome Navy": "2f3a52",
    "Awesome Blue": "9fb6d3", "Awesome Peach": "efcfbf",
}
NEUTRO = "2c2d30"

# tonos por modelo: el mismo nombre cambia de una generación a otra (los Blue, Pink o Yellow no son iguales)
_F = {
    ("iphone-18-pro-max", "iphone-18-pro"): dict(Black="2c2c2e", Silver="dcdcdc", Glacier="c8d6de", Burgundy="33121b"),
    ("iphone-duo",): {"Night Sky": "2e3038", "Star White": "ebe8e2"},
    ("iphone-17e",): {"Black": "2b2b2d", "White": "f0efeb", "Soft Pink": "f0d6d6"},
    ("iphone-17-pro-max", "iphone-17-pro"): {"Silver": "d9d9d9", "Cosmic Orange": "d4682b", "Deep Blue": "2f3a52"},
    ("iphone-17",): {"Black": "2c2c2e", "White": "f2f2f0", "Mist Blue": "9fb5cf", "Sage": "a6b38c", "Lavender": "d6c8e6"},
    ("iphone-air",): {"Space Black": "262628", "Cloud White": "f3f3ef", "Light Gold": "eadcbd", "Sky Blue": "c3d8ea"},
    ("iphone-16e",): {"Black": "2c2c2e", "White": "f0efeb"},
    ("iphone-16-pro-max", "iphone-16-pro"): {"Black Titanium": "3c3c3d", "White Titanium": "eeede8", "Natural Titanium": "c0b9ae", "Desert Titanium": "c4a88f"},
    ("iphone-16-plus", "iphone-16"): {"Black": "3a3d40", "White": "f5f5f3", "Pink": "f0b6d4", "Teal": "a9d0cc", "Ultramarine": "8e9ff0"},
    ("iphone-15-pro-max", "iphone-15-pro"): {"Black Titanium": "3b3b3d", "White Titanium": "eeede7", "Blue Titanium": "394656", "Natural Titanium": "bab4a9"},
    ("iphone-15-plus", "iphone-15"): {"Black": "35393b", "Blue": "cfdfe8", "Green": "cdd6c4", "Yellow": "eee6c3", "Pink": "eccfd1"},
    ("iphone-14-pro-max", "iphone-14-pro"): {"Silver": "eef0f0", "Gold": "f1e5cb", "Space Black": "3d3b3a", "Deep Purple": "5b4f65"},
    ("iphone-14-plus", "iphone-14"): {"Midnight": "242a31", "Starlight": "f4efe8", "(PRODUCT)RED": "b5121b", "Blue": "a7bccf", "Purple": "dcd2e6", "Yellow": "f5e17a"},
    ("iphone-se-3-a-generacion",): {"(PRODUCT)RED": "b5121b", "Starlight": "f4efe8", "Midnight": "242a31"},
    ("galaxy-s26-plus", "galaxy-s26"): {"Black": "2b2b2d", "Cobalt Violet": "5b4e8c", "Sky Blue": "a9c7e3", "White": "efefed"},
    ("galaxy-s26-fe",): {"Graphite": "3a3b3e", "Blueberry": "38456a", "Pistachio": "c5d4b4"},
    ("galaxy-s25-ultra",): {"Titanium Silverblue": "9eaabb", "Titanium Black": "38393b", "Titanium Whitesilver": "e0e0de", "Titanium Gray": "7c7c7d"},
    ("galaxy-s25-edge",): {"Titanium Icyblue": "bccdda", "Titanium Silver": "c9cacb", "Titanium Jetblack": "2a2b2d"},
    ("galaxy-s25-plus", "galaxy-s25"): {"Icyblue": "c8dbe9", "Mint": "d3ebdd", "Navy": "27304a", "Silver Shadow": "bbbec2"},
    ("galaxy-s25-fe",): {"Icyblue": "c8dbe9", "Jetblack": "2a2b2d", "Navy": "27304a", "White": "efefed"},
    ("galaxy-s24-ultra",): {"Titanium Black": "3a3a3c", "Titanium Grey": "8f8c88", "Titanium Violet": "5e5a6e", "Titanium Yellow": "eadfb2"},
    ("galaxy-s24-plus", "galaxy-s24"): {"Onyx Black": "2f2f31", "Marble Grey": "c6c5c0", "Cobalt Violet": "7461a6", "Amber Yellow": "f0d98a"},
    ("galaxy-s24-fe",): {"Blue": "a4bcd6", "Graphite": "3b3c3f", "Gray": "9a9b9d", "Mint": "cfe6d6", "Yellow": "f1e3a0"},
    ("galaxy-s23-ultra", "galaxy-s23-plus", "galaxy-s23"): {"Phantom Black": "2c2d31", "Cream": "ece4d2", "Green": "8d9e88", "Lavender": "d6cbe5"},
    ("galaxy-s23-fe",): {"Graphite": "3b3c3f", "Cream": "ece4d2", "Purple": "b5a6cf", "Mint": "cfe6d6"},
    ("galaxy-s22-ultra",): {"Phantom White": "eae9e5", "Phantom Black": "2c2d31", "Green": "3d5248", "Burgundy": "5a1f2b"},
    ("galaxy-s22-plus", "galaxy-s22"): {"Phantom White": "eae9e5", "Phantom Black": "2c2d31", "Green": "3d5248", "Pink Gold": "e9cbbd"},
    ("galaxy-s21-fe",): {"White": "efefed", "Graphite": "3b3c3f", "Lavender": "c9bde0", "Olive": "8a8f6c"},
    ("galaxy-a57-5g",): {"Awesome Lilac": "cdbfe0", "Awesome Icyblue": "c3d6e4", "Awesome Navy Blue": "2d3851", "Awesome Gray": "8e9093"},
    ("galaxy-a37-5g",): {"Awesome Graygreen": "9ca79e", "Awesome Lavender": "c9bce0", "Awesome Charcoal": "37393c", "Awesome White": "ecebe9"},
    ("galaxy-a27-5g",): {"Black": "2b2c2e", "Blue": "a9c0dc", "Light Green": "cfe3c8", "Light Pink": "efd2d6"},
    ("galaxy-a17-lte",): {"Black": "2b2c2e", "Gray": "8e9093", "Light Blue": "c4d8e8"},
    ("galaxy-a07",): {"Black": "2b2c2e", "Light Violet": "cbc0de", "Dark Green": "3c4a40"},
    ("galaxy-a36-5g",): {"Awesome Lavender": "c9bce0", "Awesome White": "ecebe9", "Awesome Lime": "dbe6a6", "Awesome Black": "2b2c2f"},
    ("galaxy-a26-5g",): {"Black": "2b2c2e", "White": "efefed", "Mint": "c6e3d4", "Peach Pink": "f0cfc2"},
    ("galaxy-a35-5g",): {"Awesome Iceblue": "c2d5e3", "Awesome Lilac": "c9b9dd", "Awesome Lemon": "eee8a8", "Awesome Navy": "2f3a52"},
    ("galaxy-a53-5g",): {"Awesome Black": "2b2c2f", "Awesome White": "ececea", "Awesome Blue": "a2b9d6", "Awesome Peach": "f1d0c0"},
}
POR_MODELO = {sl: d for slugs, d in _F.items() for sl in slugs}




def base(slug, dim, **kw):
    s = dict(slug=slug, dim=dim)
    s.update(kw)
    return s


# ----------------------------------------------------------------- familias iPhone
def iphone_pro(slug, dim, gen):
    W, H, D = dim
    w = 0.535 * W if W < 75 else 0.53 * W
    x0 = y0 = 3.6
    L = lambda fx, fy: (x0 + fx * w, y0 + fy * w)
    return base(slug, dim, radio=11.5 if W < 75 else 12.5, canto=0.8, segs_canto=4, corte="isla", bisel=1.7,
                isla=dict(x=x0, y=y0, w=w, h=w, r=w * 0.24, alto=1.25, canto=1.0),
                lentes=[(*L(0.28, 0.28), 0.41 * w), (*L(0.28, 0.725), 0.41 * w), (*L(0.735, 0.5), 0.41 * w)],
                destello=[(*L(0.75, 0.2), 0.12 * w)], sensores=[(*L(0.75, 0.8), 0.12 * w)], prot_lente=1.5,
                rug_dorso=0.48, rug_isla=0.06, rug_marco=0.34 if gen >= 15 else 0.08,
                botones=[("izq", 26, 6 if gen >= 15 else 9), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16)]
                + ([("der", 75 if W < 75 else 82, 13)] if gen == 16 else []))


def iphone_meseta(slug, dim):
    W, H, D = dim
    h = 0.29 * H
    k = 1.0 if W < 75 else 1.07
    d = 17.6 * k
    return base(slug, dim, radio=11.5 if W < 75 else 12.5, canto=0.9, segs_canto=4, corte="isla", bisel=1.6,
                isla=dict(x=2.2, y=2.2, w=W - 4.4, h=h, r=11.0, alto=1.3, canto=1.1, material="cuerpo"),
                lentes=[(13.2 * k, 13.2 * k, d), (13.2 * k, 32.6 * k, d), (32.0 * k, 22.9 * k, d)],
                destello=[(W - 13.5, 12.0, 5.0)], sensores=[(W - 13.5, 30.0, 5.0)], prot_lente=1.5,
                panel=(3.0, h + 4.4, W - 6.0, H - h - 7.4),
                metal_dorso=1.0, rug_dorso=0.4, rug_isla=0.4, metal_isla=1.0, rug_marco=0.26,
                botones=[("izq", 26, 6), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16), ("der", 80 if W < 75 else 87, 13)])


def iphone_diagonal(slug, dim, contorno=False):
    W, H, D = dim
    w = 0.45 * W
    x0 = y0 = 4.0
    L = lambda fx, fy: (x0 + fx * w, y0 + fy * w)
    return base(slug, dim, radio=11.0 if W < 75 else 12.0, canto=1.6 if contorno else 0.8, segs_canto=5,
                corte="isla" if contorno else "muesca", bisel=2.0,
                isla=dict(x=x0, y=y0, w=w, h=w, r=w * 0.24, alto=1.0, canto=0.8),
                lentes=[(*L(0.28, 0.28), 0.37 * w), (*L(0.72, 0.72), 0.37 * w)],
                destello=[(*L(0.74, 0.26), 0.12 * w)], sensores=[(*L(0.27, 0.74), 0.05 * w)], prot_lente=1.0,
                rug_dorso=0.42 if contorno else 0.1, rug_isla=0.06, rug_marco=0.24,
                botones=[("izq", 26, 6), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16)])


def iphone_pastilla(slug, dim):
    W, H, D = dim
    w, h = 0.255 * W, 0.5 * W
    x0, y0 = 4.6, 4.6
    cx = x0 + w / 2
    return base(slug, dim, radio=11.0 if W < 75 else 12.0, canto=1.6, segs_canto=5, corte="isla", bisel=1.8,
                isla=dict(x=x0, y=y0, w=w, h=h, r=w / 2, alto=1.0, canto=0.8),
                lentes=[(cx, y0 + 0.26 * h, 0.8 * w), (cx, y0 + 0.74 * h, 0.8 * w)],
                destello=[(x0 + w + 4.5, y0 + 5.0, 4.6)], sensores=[(x0 + w + 4.5, y0 + 11.0, 1.2)], prot_lente=1.0,
                rug_dorso=0.42, rug_isla=0.06, rug_marco=0.24,
                botones=[("izq", 26, 6), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16), ("der", 80 if W < 75 else 86, 13)])


def iphone_simple(slug, dim):
    W, H, D = dim
    return base(slug, dim, radio=11.0, canto=1.4, segs_canto=5, corte="muesca", bisel=2.2,
                lentes=[(11.5, 11.5, 13.5, False)], destello=[(22.5, 8.0, 4.2)], prot_lente=1.4,
                rug_dorso=0.38, rug_marco=0.28,
                botones=[("izq", 26, 6), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16)])


def iphone_se(slug, dim):
    W, H, D = dim
    return base(slug, dim, radio=10.0, canto=D * 0.46, segs_canto=8, umbral_cara=0.96, corte="biseles", bisel=3.8, bisel_extra=34, display_dy=0,
                lentes=[(8.8, 8.8, 8.6, False)], destello=[(17.2, 8.8, 3.6)], sensores=[(13.0, 8.8, 0.9)], prot_lente=0.8,
                rug_dorso=0.1, rug_marco=0.28,
                botones=[("izq", 16, 7), ("izq", 28, 8), ("izq", 40, 8), ("der", 30, 10)])


def iphone_air(slug, dim):
    W, H, D = dim
    return base(slug, dim, radio=12.0, canto=0.8, segs_canto=4, corte="isla", bisel=1.6,
                isla=dict(x=2.2, y=2.2, w=W - 4.4, h=21.0, r=10.5, alto=1.9, canto=1.4, material="cuerpo"),
                lentes=[(13.0, 12.7, 15.0)], destello=[(W - 15.0, 12.7, 4.4)], sensores=[(W - 22.0, 12.7, 1.1)], prot_lente=1.2,
                rug_dorso=0.42, rug_isla=0.18, rug_marco=0.12,
                botones=[("izq", 26, 6), ("izq", 38, 10), ("izq", 51, 10), ("der", 38, 16), ("der", 84, 13)])


def iphone_duo(slug, dim):
    W, H, D = dim
    w = 0.62 * W
    return base(slug, dim, radio=11.0, canto=1.2, segs_canto=5, corte="isla", bisel=2.2, bisagra=True,
                isla=dict(x=6.0, y=5.0, w=w, h=23.0, r=11.5, alto=1.6, canto=1.2),
                lentes=[(17.5, 16.5, 17.5), (36.0, 16.5, 17.5)], destello=[(6.0 + w - 7.5, 16.5, 4.4)], prot_lente=1.3,
                rug_dorso=0.38, rug_marco=0.2,
                botones=[("der", 22, 14), ("der", 40, 8)])


# ----------------------------------------------------------------- familias Samsung
def gx_individual(slug, dim, k=1.0, radio=9.5, canto=1.2, corte="punto", aros=1.3):
    W, H, D = dim
    x = 12.5 * k
    return base(slug, dim, radio=radio, canto=canto, segs_canto=5, corte=corte, bisel=1.6,
                lentes=[(x, 13.5 * k, 12.2 * k, False), (x, 28.3 * k, 12.2 * k, False), (x, 43.1 * k, 12.2 * k, False)],
                destello=[(x + 12.5 * k, 12.0 * k, 4.0)], prot_lente=aros, rug_dorso=0.4, rug_marco=0.22,
                botones=[("der", 30, 20), ("der", 54, 11)])


def gx_pastilla(slug, dim, n=3, corte="punto", radio=10.5, canto=1.6, bisel=1.8, prot=1.2, k=1.0):
    W, H, D = dim
    w = 15.5 * k
    paso = 14.6 * k
    h = paso * (n - 1) + w
    x0, y0 = 6.0, 5.0
    cx = x0 + w / 2
    return base(slug, dim, radio=radio, canto=canto, segs_canto=6, corte=corte, bisel=bisel,
                bisel_extra=1.5 if corte == "gota" else 0, display_dy=0.75 if corte == "gota" else 0,
                isla=dict(x=x0, y=y0, w=w, h=h, r=w / 2, alto=1.0, canto=0.8),
                lentes=[(cx, y0 + w / 2 + i * paso, 12.4 * k) for i in range(n)],
                destello=[(x0 + w + 5.5, y0 + 6.0, 4.0)], prot_lente=prot, rug_dorso=0.36, rug_marco=0.4, metal_marco=0.7,
                botones=[("der", 32, 22), ("der", 58, 12)])


def gx_contorno(slug, dim, radio=9.0):
    W, H, D = dim
    return base(slug, dim, radio=radio, canto=1.2, segs_canto=5, corte="punto", bisel=1.6,
                isla=dict(x=-0.3, y=-0.3, w=23.0, h=51.0, r=radio, alto=0.9, canto=0.6, material="marco"),
                lentes=[(11.6, 13.0, 12.0), (11.6, 27.6, 12.0), (11.6, 42.2, 12.0)],
                destello=[(27.0, 11.5, 4.0)], prot_lente=0.9, rug_dorso=0.38, rug_marco=0.26,
                botones=[("der", 30, 20), ("der", 54, 11)])


def gx_ultra(slug, dim, radio, canto, isla=False, curva=False):
    W, H, D = dim
    x1, x2 = 14.0, 31.0
    ys = (14.0, 31.0, 48.0)
    return base(slug, dim, radio=radio, canto=canto, segs_canto=8 if curva else 4, umbral_cara=0.97 if curva else 0.92,
                corte="punto", bisel=1.4,
                isla=dict(x=5.6, y=5.6, w=16.8, h=50.8, r=8.4, alto=0.9, canto=0.7) if isla else None,
                lentes=[(x1, y, 15.4, bool(isla)) for y in ys] + [(x2, 31.0, 13.0, False)],
                destello=[(x2, 18.5, 4.0)], sensores=[(x2, 11.5, 3.2)], prot_lente=1.5,
                rug_dorso=0.45, rug_marco=0.3,
                botones=[("der", 34, 22), ("der", 60, 12)])


def gx_edge(slug, dim):
    W, H, D = dim
    return base(slug, dim, radio=10.0, canto=0.9, segs_canto=4, corte="punto", bisel=1.5,
                isla=dict(x=5.5, y=5.0, w=18.0, h=33.0, r=9.0, alto=1.6, canto=1.2),
                lentes=[(14.5, 14.0, 13.6), (14.5, 29.0, 13.6)], destello=[(29.0, 12.5, 4.0)], prot_lente=1.0,
                rug_dorso=0.36, rug_marco=0.28, botones=[("der", 32, 20), ("der", 56, 11)])


def gx_a53(slug, dim):
    W, H, D = dim
    return base(slug, dim, radio=10.0, canto=1.8, segs_canto=6, corte="punto", bisel=2.0, bisel_extra=1.0, display_dy=0.5,
                isla=dict(x=5.0, y=5.0, w=31.0, h=31.0, r=7.5, alto=1.0, canto=0.8, material="cuerpo"),
                lentes=[(13.0, 13.0, 12.6), (13.0, 28.0, 11.0), (28.0, 13.0, 11.0), (28.0, 27.5, 7.0)],
                destello=[(40.0, 11.0, 4.0)], prot_lente=0.9, rug_dorso=0.55, metal_marco=0.0, rug_marco=0.5,
                botones=[("der", 34, 22), ("der", 60, 12)])


def construir_modelos():
    M = {}
    ip = [
        ("iphone-18-pro-max", (163.4, 78.0, 8.75), "meseta"), ("iphone-18-pro", (150.0, 71.9, 8.75), "meseta"),
        ("iphone-17-pro-max", (163.4, 78.0, 8.75), "meseta"), ("iphone-17-pro", (150.0, 71.9, 8.75), "meseta"),
        ("iphone-duo", (117.8, 84.1, 11.3), "duo"), ("iphone-17e", (146.7, 71.5, 7.8), "simple"),
        ("iphone-17", (149.6, 71.5, 7.95), "pastilla"), ("iphone-air", (156.2, 74.7, 5.64), "air"),
        ("iphone-16e", (146.7, 71.5, 7.8), "simple"), ("iphone-16-pro-max", (163.0, 77.6, 8.25), ("pro", 16)),
        ("iphone-16-pro", (149.6, 71.5, 8.25), ("pro", 16)), ("iphone-16-plus", (160.9, 77.8, 7.8), "pastilla"),
        ("iphone-16", (147.6, 71.6, 7.8), "pastilla"), ("iphone-15-pro-max", (159.9, 76.7, 8.25), ("pro", 15)),
        ("iphone-15-pro", (146.6, 70.6, 8.25), ("pro", 15)), ("iphone-15-plus", (160.9, 77.8, 7.8), "diag15"),
        ("iphone-15", (147.6, 71.6, 7.8), "diag15"), ("iphone-14-pro-max", (160.7, 77.6, 7.85), ("pro", 14)),
        ("iphone-14-pro", (147.5, 71.5, 7.85), ("pro", 14)), ("iphone-14-plus", (160.8, 78.1, 7.8), "diag14"),
        ("iphone-14", (146.7, 71.5, 7.8), "diag14"), ("iphone-se-3-a-generacion", (138.4, 67.3, 7.3), "se"),
    ]
    for slug, (h, w, d), f in ip:
        dim = (w, h, d)
        if isinstance(f, tuple): s = iphone_pro(slug, dim, f[1])
        elif f == "meseta": s = iphone_meseta(slug, dim)
        elif f == "duo": s = iphone_duo(slug, dim)
        elif f == "simple": s = iphone_simple(slug, dim)
        elif f == "pastilla": s = iphone_pastilla(slug, dim)
        elif f == "air": s = iphone_air(slug, dim)
        elif f == "diag15": s = iphone_diagonal(slug, dim, True)
        elif f == "diag14": s = iphone_diagonal(slug, dim, False)
        else: s = iphone_se(slug, dim)
        M[slug] = s
    gx = [
        ("galaxy-s26-ultra", (163.6, 78.1, 7.9), lambda s, d: gx_ultra(s, d, 9.0, 0.9, isla=True)),
        ("galaxy-s26-plus", (158.4, 75.8, 7.3), lambda s, d: gx_pastilla(s, d, 3, radio=10.0, canto=1.1, bisel=1.5, prot=1.1, k=1.03)),
        ("galaxy-s26", (149.6, 71.7, 7.2), lambda s, d: gx_pastilla(s, d, 3, radio=9.8, canto=1.1, bisel=1.5, prot=1.1)),
        ("galaxy-s26-fe", (161.6, 76.9, 7.4), lambda s, d: gx_pastilla(s, d, 3, radio=10.0, canto=1.2, bisel=1.7, prot=1.1, k=1.03)),
        ("galaxy-s25-ultra", (162.8, 77.6, 8.2), lambda s, d: gx_ultra(s, d, 8.0, 0.9)),
        ("galaxy-s25-edge", (158.2, 75.6, 5.8), gx_edge),
        ("galaxy-s25-plus", (158.4, 75.8, 7.3), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s25", (146.9, 70.5, 7.2), lambda s, d: gx_individual(s, d)),
        ("galaxy-s25-fe", (161.3, 76.6, 7.4), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s24-ultra", (162.3, 79.0, 8.6), lambda s, d: gx_ultra(s, d, 3.6, 0.9)),
        ("galaxy-s24-plus", (158.5, 75.9, 7.7), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s24", (147.0, 70.6, 7.6), lambda s, d: gx_individual(s, d)),
        ("galaxy-s24-fe", (162.0, 77.3, 8.0), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s23-ultra", (163.4, 78.1, 8.9), lambda s, d: gx_ultra(s, d, 4.5, 8.9 * 0.44, curva=True)),
        ("galaxy-s23-plus", (157.8, 76.2, 7.6), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s23", (146.3, 70.9, 7.6), lambda s, d: gx_individual(s, d)),
        ("galaxy-s23-fe", (158.0, 76.5, 8.2), lambda s, d: gx_individual(s, d, 1.03)),
        ("galaxy-s22-ultra", (163.3, 77.9, 8.9), lambda s, d: gx_ultra(s, d, 4.5, 8.9 * 0.44, curva=True)),
        ("galaxy-s22-plus", (157.4, 75.8, 7.6), lambda s, d: gx_contorno(s, d, 9.5)),
        ("galaxy-s22", (146.0, 70.6, 7.6), lambda s, d: gx_contorno(s, d, 9.0)),
        ("galaxy-s21-fe", (155.7, 74.5, 7.9), lambda s, d: gx_contorno(s, d, 9.5)),
        ("galaxy-a57-5g", (161.5, 76.8, 6.9), lambda s, d: gx_pastilla(s, d, 3, canto=1.3)),
        ("galaxy-a37-5g", (162.9, 78.2, 7.4), lambda s, d: gx_pastilla(s, d, 3)),
        ("galaxy-a27-5g", (162.4, 78.2, 7.8), lambda s, d: gx_pastilla(s, d, 3)),
        ("galaxy-a18-lte", (164.4, 77.9, 7.7), lambda s, d: gx_pastilla(s, d, 3, corte="gota", bisel=2.4)),
        ("galaxy-a17-lte", (164.4, 77.9, 7.5), lambda s, d: gx_pastilla(s, d, 3, corte="gota", bisel=2.4)),
        ("galaxy-a08-lte", (167.4, 77.4, 8.0), lambda s, d: gx_pastilla(s, d, 2, corte="gota", bisel=2.6)),
        ("galaxy-a07s-lte", (167.4, 77.4, 7.6), lambda s, d: gx_pastilla(s, d, 2, corte="gota", bisel=2.6)),
        ("galaxy-a07", (167.4, 77.4, 7.6), lambda s, d: gx_pastilla(s, d, 2, corte="gota", bisel=2.6)),
        ("galaxy-a36-5g", (162.9, 78.2, 7.4), lambda s, d: gx_pastilla(s, d, 3)),
        ("galaxy-a26-5g", (164.0, 77.5, 7.7), lambda s, d: gx_pastilla(s, d, 3, corte="gota", bisel=2.4)),
        ("galaxy-a35-5g", (161.7, 78.0, 8.2), lambda s, d: gx_individual(s, d, 1.0, radio=10.5, canto=1.8, aros=1.0)),
        ("galaxy-a53-5g", (159.6, 74.8, 8.1), gx_a53),
    ]
    for slug, (h, w, d), f in gx:
        M[slug] = f(slug, (w, h, d))
    return M


MODELOS = construir_modelos()

PREDETERMINADO = {"iphone-18-pro-max": "Burgundy", "iphone-18-pro": "Burgundy", "iphone-17-pro-max": "Cosmic Orange", "iphone-17-pro": "Cosmic Orange"}
MATERIALES_COLOR = ["Cuerpo", "Marco", "Isla", "Anillo", "Antena", "Vidrio"]


def colores_de(slug, lista):
    propios = POR_MODELO.get(slug, {})
    return {c: propios.get(c) or COLORES[c] for c in lista if c in propios or c in COLORES}


def poner_color(s, hexa):
    s["color"] = dict(cuerpo=hexa, marco=hexa, isla=hexa, anillo=hexa)
    return s


import json as _json, os as _os
_ref = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "catalogo.json"), encoding="utf-8"))
for _slug, _s in MODELOS.items():
    _cols = _ref.get(_slug, {}).get("colores", [])
    _s["colores"] = colores_de(_slug, _cols)
    _pred = PREDETERMINADO.get(_slug) or next((c for c in _cols if c in _s["colores"]), None)
    _s["color_nombre"] = _pred
    poner_color(_s, _s["colores"][_pred] if _pred else NEUTRO)
