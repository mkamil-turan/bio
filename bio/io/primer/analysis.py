from typing import Optional
from bio.io.dna import Dna

def find_forward_primer(
        dna: Dna,
        primer: str,
        verbose: Optional[bool] = False
) -> Optional[int]:
    """
    Forward Primer'ı DNA dizisinde arar.
    Args:
        dna: DNA dizisi (Dna objesi)
        primer: Forward primer dizisi (5' -> 3')
        verbose : Detaylı çıktı göster
    Returns: 
        primer'ın başlangıç pozisyonu veya bulunamazsa None   
    """

    primer = primer.upper().strip()
    dna_seq = dna.sequence.upper()

    if primer in dna_seq:
        position = dna_seq.find(primer)
        print(f"Forward primer bulundu: pozisyon {position}-{position + len(primer)}")
        return position
    else:
        print("Forward primer bulunamadı!")
        return None

def find_reverse_primer(
        dna : Dna,
        primer :str, 
) -> Optional[int]:
    """reverse primeri DNA dizinsde arar.
    primer revers -> complement işleminden geçirilir,sonra aranır """

    primer = primer.upper().strip()
    dna_seq = dna.sequence.upper()

    primer_dna = Dna(primer)
    search_seq = primer_dna.reverse().complement().sequence

    print(f"Reverse primer: {primer} -> aranacak: {search_seq}")

    if search_seq in dna_seq:
        position = dna_seq.find(search_seq)
        print(f"Reverse primer bulundu: pozisyon {position}-{position + len(primer)}")
        return position
    else:
        print("Reverse primer bulunamadı!")
        return None

def analyze_primer_pair(dna: Dna, forward_primer : str, reverse_primer : str) -> Optional[dict]:
    """
    Primer çiftini analiz eder ve DNA üzerindeki konumlarını gösterir.
    """
    
    print("DNA ÇİFT SARMAL YAPISI")

    seq_preview = dna.sequence[:40] if len(dna.sequence) > 80 else dna.sequence
    seq_end = f"...{dna.sequence[-40:]}" if len(dna.sequence) > 80 else ""
    print(f"Template (5'→3'): {seq_preview}{seq_end}")

    complement = dna.complement()
    complement_preview = complement.sequence[:40] if len(complement.sequence) > 80 else complement.sequence
    complement_end = f"...{complement.sequence[-40:]}" if len(complement.sequence) > 80 else ""
    print(f"Complement (3'→5'): {complement_preview}{complement_end}")

    print(f"Forward primer")
    print(f"Primer (5' -> 3'): {forward_primer}")
    # Template strand ile aynı dizilimde ve complement strande bağlanır.

    fwd_pos = find_forward_primer(dna, forward_primer)
    
    print("Reverse Primer")
    print(f"Primer (5' -> 3'): {reverse_primer}")
    # Template strand'de aranır ve complement strande bağlanır.

    rev_pos = find_reverse_primer(dna, reverse_primer)

    if fwd_pos is None or rev_pos is None:
        print("\n✗ PCR yapılamaz: Primerlerden biri bulunamadı!")
        return None

    amplicon_length = (rev_pos + len(reverse_primer)) - fwd_pos
    # reverse primer başlangıcı ve sonu tespit edilir forward başlangıcından çıkarılır
    print(f"Amplicon uzunluğu: {amplicon_length} bp")
    print(f"Forward pozisyon: {fwd_pos}")
    print(f"Reverse pozisyon: {rev_pos}")

    result = {
        "forward_pos": fwd_pos,
        "reverse_pos": rev_pos,
        "amplicon_length": amplicon_length,
        "forward_primer": forward_primer,
        "reverse_primer": reverse_primer
    }

    return result


