# Bio - Biyoinformatik Analiz Aracı

Bu proje, biyolojik dizilerin (DNA, RNA, Protein) analizi, işlenmesi ve çeşitli veritabanlarından (örneğin HGNC) veri çekilmesi amacıyla geliştirilmekte olan bir Python kütüphanesidir.

> **Not:** Bu proje şu anda geliştirme aşamasındadır ve henüz tamamlanmamıştır. (Ceren tez çalışması)

## Özellikler

Proje şu anki haliyle aşağıdaki temel özellikleri sunmaktadır:

*   **Dizi İşlemleri:**
    *   **DNA:** DNA dizileri için ters (reverse), tamamlayıcı (complement) alma ve yön bilgisi (5'-3') desteği.
    *   **Protein:** Protein dizileri için karmaşıklık analizi (Shannon entropisi vb.) ve özellik hesaplamaları.
*   **Dosya Okuma (Parsing):**
    *   **FASTA:** FASTA formatındaki dosyaların okunması ve başlık bilgilerinden özellik çıkarımı.
*   **Veri Çekme (Fetching):**
    *   **HGNC:** HGNC (HUGO Gene Nomenclature Committee) veritabanından gen verilerinin indirilmesi ve sorgulanması.

## Kurulum

Projeyi yerel ortamınızda çalıştırmak için repoyu klonlayabilirsiniz:

```bash
git clone https://github.com/kullanici_adi/bio.git
cd bio
```

Projenin çalışması için gerekli temel Python kütüphanelerinin (örneğin `requests`, `pandas` vb.) yüklü olduğundan emin olun.

## Kullanım Örnekleri

### 1. DNA Dizisi Oluşturma ve İşleme

```python
from bio.io.dna import Dna

# Bir DNA nesnesi oluşturma
dna_seq = Dna("ATGCGTAC", name="Ornek_Gen")

print(dna_seq)
# Çıktı: Ornek_Gen:5'-ATGCGTAC-3' [8] <Molecule.DNA>

# Tamamlayıcı (Complement) alma
print(dna_seq.complement())
# Çıktı: Ornek_Gen_comp:3'-TACGCATG-5' ...
```

### 2. Protein Analizi

```python
from bio.io.protein import Protein

prot_seq = Protein("MKWVTFISLLFLFSSAYSRGVFRR", name="Ornek_Protein")

# Karmaşıklık analizi
complexity = prot_seq.complexity()
print(f"Shannon Entropisi: {complexity['H']}")
```

### 3. FASTA Dosyası Okuma

```python
from bio.parsers.fasta import Fasta

# Bir FASTA dosyasındaki dizileri okuma
for record in Fasta.iter_file("ornek.fasta"):
    print(f"Başlık: {record['header']}")
    print(f"Dizi: {record['sequence'][:10]}...")
```

### 4. HGNC Verisi Çekme

```python
from bio.fetch.hgnc import Hgnc

hgnc = Hgnc()
# HGNC verilerini indirir ve önbelleğe alır
```

## Proje Yapısı

```
bio/
├── data/       # Biyolojik veriler (kodonlar, amino asit özellikleri vb.)
├── fetch/      # Dış kaynaklardan veri çekme modülleri (HGNC vb.)
├── io/         # Dizi giriş/çıkış işlemleri (DNA, Protein, RNA)
├── parsers/    # Dosya formatı ayrıştırıcıları (FASTA)
└── types/      # Tip tanımlamaları
```

## Katkıda Bulunma

Bu proje henüz geliştirme aşamasındadır. Hatalar veya eksik özellikler olabilir.
# bio
