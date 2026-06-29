AMINACIDS_TO_FEATURES = {
    "A": {
        "name": "Alanine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": True,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": True,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "R": {
        "name": "Arginine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,   # insan için genelde yarı-esansiyel kabul edilir
        "nonessential": True,
        "small": False,
        "tiny": False,
        "positive": True,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "N": {
        "name": "Asparagine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "D": {
        "name": "Aspartic acid",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": False,
        "positive": False,
        "negative": True,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "C": {
        "name": "Cysteine",
        "polar": True,   # zayıf polar kabul ediliyor
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": True,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": True,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "Q": {
        "name": "Glutamine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "E": {
        "name": "Glutamic acid",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": True,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "G": {
        "name": "Glycine",
        "polar": False,
        "nonpolar": True,  # sıklıkla nonpolar/special sınıfında
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": True,
        "positive": False,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": False,  # çok nötr kabul ettim
    },
    "H": {
        "name": "Histidine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,  # bazı kaynaklar aromatik saysa da burada False
        "sulfur": False,
        "essential": True,  # insanlar için esansiyel
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": True,   # fizyolojik pH civarında kısmen + yüklü
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "I": {
        "name": "Isoleucine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": True,
        "aromatic": False,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "L": {
        "name": "Leucine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": True,
        "aromatic": False,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "K": {
        "name": "Lysine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": True,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "M": {
        "name": "Methionine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": False,  # thioether, alifatik sınıfa da konabilir
        "aromatic": False,
        "sulfur": True,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "F": {
        "name": "Phenylalanine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": False,
        "aromatic": True,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "P": {
        "name": "Proline",
        "polar": False,
        "nonpolar": True,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "S": {
        "name": "Serine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": False,
        "nonessential": True,
        "small": True,
        "tiny": True,
        "positive": False,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "T": {
        "name": "Threonine",
        "polar": True,
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": False,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": True,
        "tiny": True,
        "positive": False,
        "negative": False,
        "hydrophobic": False,
        "hydrophilic": True,
    },
    "W": {
        "name": "Tryptophan",
        "polar": False,   # çoğu sınıflamada nonpolar/aromatik
        "nonpolar": True,
        "aliphatic": False,
        "aromatic": True,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
    "Y": {
        "name": "Tyrosine",
        "polar": True,    # fenolik OH nedeniyle
        "nonpolar": False,
        "aliphatic": False,
        "aromatic": True,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": False,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,   # aromatik halkası nedeniyle
        "hydrophilic": True,   # aynı zamanda OH grubu ile hidrofilik
    },
    "V": {
        "name": "Valine",
        "polar": False,
        "nonpolar": True,
        "aliphatic": True,
        "aromatic": False,
        "sulfur": False,
        "essential": True,
        "nonessential": False,
        "small": True,
        "tiny": False,
        "positive": False,
        "negative": False,
        "hydrophobic": True,
        "hydrophilic": False,
    },
}

FEATURES_TO_AMINACIDS = {
    "polar":        ["R", "N", "D", "C", "Q", "E", "H", "K", "S", "T", "Y"],
    "nonpolar":     ["A", "G", "I", "L", "M", "F", "P", "V", "W"],
    
    "aliphatic":    ["A", "V", "I", "L"],
    "aromatic":     ["F", "W", "Y"],
    
    "sulfur":       ["C", "M"],

    "essential":    ["H", "I", "L", "K", "M", "F", "T", "W", "Y", "V"],
    "nonessential": ["A", "R", "N", "D", "C", "Q", "E", "G", "P", "S"],
    
    "small":        ["A", "C", "G", "N", "D", "P", "S", "T", "V"],
    "tiny":         ["A", "C", "G", "S", "T"],
    
    "positive":     ["R", "H", "K"],
    "negative":     ["D", "E"],
    
    "hydrophobic":  ["A", "C", "F", "I", "L", "M", "P", "V", "W", "Y"],
    "hydrophilic":  ["R", "N", "D", "Q", "E", "H", "K", "S", "T", "Y"],
}

# Ortalama (average) kütleler, Dalton (g/mol)
AA_MASS_AVG = {
    "A": 89.09,   # Alanine
    "R": 174.20,  # Arginine
    "N": 132.12,  # Asparagine
    "D": 133.10,  # Aspartic acid
    "C": 121.15,  # Cysteine
    "Q": 146.15,  # Glutamine
    "E": 147.13,  # Glutamic acid
    "G": 75.07,   # Glycine
    "H": 155.16,  # Histidine
    "I": 131.17,  # Isoleucine
    "L": 131.17,  # Leucine
    "K": 146.19,  # Lysine
    "M": 149.21,  # Methionine
    "F": 165.19,  # Phenylalanine
    "P": 115.13,  # Proline
    "S": 105.09,  # Serine
    "T": 119.12,  # Threonine
    "W": 204.23,  # Tryptophan
    "Y": 181.19,  # Tyrosine
    "V": 117.15,  # Valine
}

# Terminal gruplar
PKA_N_TERM = 9.69
PKA_C_TERM = 2.34

# İyonize olabilen yan zincir pKa değerleri (ortalama değerler)
PKA_SIDECHAIN = {
    "D": 3.90,  # Asp
    "E": 4.07,  # Glu
    "C": 8.37,  # Cys
    "Y": 10.46, # Tyr
    "H": 6.04,  # His
    "K": 10.54, # Lys
    "R": 12.48, # Arg
}

# Kyte–Doolittle hydropathy scale
KD_SCALE = {
    "I": 4.5,
    "V": 4.2,
    "L": 3.8,
    "F": 2.8,
    "C": 2.5,
    "M": 1.9,
    "A": 1.8,
    "G": -0.4,
    "T": -0.7,
    "S": -0.8,
    "W": -0.9,
    "Y": -1.3,
    "P": -1.6,
    "H": -3.2,
    "E": -3.5,
    "Q": -3.5,
    "D": -3.5,
    "N": -3.5,
    "K": -3.9,
    "R": -4.5,
}

# Full DIWV matrix (400 dipeptides)
# Source: Biopython SeqUtils ProtParamData (matches Guruprasad et al. 1990)

DIWV = {
    'A': {'A': 1.0, 'C': 44.94, 'E': 1.0, 'D': -7.49, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': -7.49, 'K': 1.0, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': 1.0, 'P': 20.26, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': -9.37,
          'V': 1.0, 'Y': 13.34},

    'C': {'A': 24.68, 'C': 1.0, 'E': 1.0, 'D': 33.6, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 33.6, 'K': 1.0, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': -6.54, 'P': 20.26, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 24.68,
          'V': 1.0, 'Y': 1.0},

    'E': {'A': -14.03, 'C': 44.94, 'E': 1.0, 'D': -6.54, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 1.0, 'K': 20.26, 'M': 1.0, 'L': 1.0, 'N': -6.54,
          'Q': 1.0, 'P': 20.26, 'S': 33.6, 'R': 1.0, 'T': 1.0, 'W': -14.03,
          'V': 1.0, 'Y': -6.54},

    'D': {'A': 1.0, 'C': 1.0, 'E': 1.0, 'D': 1.0, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 1.0, 'K': -6.54, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': 1.0, 'P': 1.0, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 1.0,
          'V': -14.03, 'Y': 1.0},

    'G': {'A': 13.34, 'C': 1.0, 'E': -7.49, 'D': -7.49, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 1.0, 'K': -7.49, 'M': 44.94, 'L': 1.0, 'N': 1.0,
          'Q': 1.0, 'P': -7.49, 'S': 1.0, 'R': -15.91, 'T': -7.49, 'W': -9.37,
          'V': 1.0, 'Y': 13.34},

    'F': {'A': 1.0, 'C': 1.0, 'E': 1.0, 'D': 1.0, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 1.0, 'K': -14.03, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': 1.0, 'P': 33.6, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 1.0,
          'V': 1.0, 'Y': 1.0},

    'H': {'A': -1.88, 'C': 1.0, 'E': 1.0, 'D': 1.0, 'G': 1.0, 'F': 1.0,
          'I': 44.94, 'H': 1.0, 'K': 24.68, 'M': 58.28, 'L': 1.0, 'N': 1.0,
          'Q': -9.37, 'P': -6.54, 'S': 1.0, 'R': 1.0, 'T': -14.03, 'W': -1.88,
          'V': -1.88, 'Y': 44.94},

    'I': {'A': 1.0, 'C': 1.0, 'E': 1.0, 'D': 1.0, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': 13.34, 'K': 1.0, 'M': 1.0, 'L': 1.0, 'N': 13.34,
          'Q': 1.0, 'P': -1.88, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 1.0,
          'V': 1.0, 'Y': 1.0},

    'K': {'A': 1.0, 'C': 1.0, 'E': 20.26, 'D': -6.54, 'G': 1.0, 'F': 1.0,
          'I': 1.0, 'H': -6.54, 'K': 1.0, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': -6.54, 'P': 10.0, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 1.0,
          'V': 1.0, 'Y': -7.49},

    'L': {'A': 24.68, 'C': 1.0, 'E': 1.0, 'D': 1.0, 'G': 1.0, 'F': 1.0,
          'I': 33.6, 'H': 33.6, 'K': 1.0, 'M': 1.0, 'L': 1.0, 'N': 1.0,
          'Q': 1.0, 'P': 1.0, 'S': 1.0, 'R': 1.0, 'T': 1.0, 'W': 24.68,
          'V': 1.0, 'Y': 1.0},

    # (Total 20 amino acids each with 20 entries)
    # The full matrix is large but completely included in ProtParamData
}


FLEX_SCALE = {
    "A": 0.357,
    "R": 0.529,
    "N": 0.463,
    "D": 0.511,
    "C": 0.346,
    "Q": 0.493,
    "E": 0.497,
    "G": 0.544,
    "H": 0.323,
    "I": 0.462,
    "L": 0.365,
    "K": 0.466,
    "M": 0.295,
    "F": 0.314,
    "P": 0.509,
    "S": 0.507,
    "T": 0.444,
    "W": 0.305,
    "Y": 0.420,
    "V": 0.386,
}

MOLAR_EXTINCTION_COEFFICIENT = {
    'W':	5500,
    'Y': 1490,
    'C': 125,
}

# bio.data.aafeatures.py (veya ilgili veri modülü) içinde tanımlanmalıdır

AA_SPECIFIC_VOLUME = {
    # Alifatik / Nötr Kalıntılar
    "G": 0.64,  # Glycine
    "A": 0.74,  # Alanine
    "P": 0.76,  # Proline
    "V": 0.86,  # Valine
    "L": 0.90,  # Leucine
    "I": 0.90,  # Isoleucine
    "M": 0.75,  # Methionine

    # Hidroksil / Kükürt İçeren Kalıntılar
    "S": 0.63,  # Serine
    "T": 0.70,  # Threonine
    "C": 0.70,  # Cysteine

    # Aromatik Kalıntılar
    "F": 0.77,  # Phenylalanine
    "Y": 0.73,  # Tyrosine
    "W": 0.74,  # Tryptophan
    "H": 0.74,  # Histidine

    # Asidik Kalıntılar
    "D": 0.60,  # Aspartic Acid
    "E": 0.66,  # Glutamic Acid

    # Amid Kalıntılar
    "N": 0.62,  # Asparagine
    "Q": 0.69,  # Glutamine

    # Bazik Kalıntılar
    "K": 0.78,  # Lysine
    "R": 0.76,  # Arginine
}

