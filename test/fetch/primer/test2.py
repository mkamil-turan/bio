from bio.io.dna import Dna 
from bio.io.primer.analysis import find_forward_primer, find_reverse_primer, analyze_primer_pair

# Derste deneme yaptığımız DNA dizisi
sequence = "ACTTGCATACGGATCGATCGATCGATCGTAGCTAGCTAGCTAGCGGATGCGTTTTAA"
# Bu dizi 5' -> 3' yönünde okunur
dna= Dna(sequence, name="Test DNA")
"""
print("DNA çift sarmal yapısı")
print("="*85)

# üst strand (5' -> 3') - Template strand
print(f"5'-{dna.sequence}-3' (Template Strand)")

# alt strand (3' -> 5') - Complement strand
complement_dna = dna.complement()
print(f"3'-{complement_dna.sequence}-5' (Complement Strand)")

print("="*85)
print("Forward Primer Arama")
print("="*85)

forward_primer = "ACTTGCATACGG"  # Dizinin başından alıyorum
print(f"\nForward Primer (5'→3'): {forward_primer}")
print(f"→ Primer template strand ile aynı dizilimde yazılır")
print(f"→ Yön: 5'→3' (soldan sağa)")
"""

forward = "ACTTGCATACGG"
reverse = "TTAAAACGCATCC"  

result = analyze_primer_pair(dna, forward, reverse)