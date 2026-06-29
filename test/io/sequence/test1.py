import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from bio.io.sequence import Sequence

s1 = Sequence("ATGCATGC")
s2 = Sequence("ATAATGCTGCTGCTGCTGCTGCATGCTGCTGCTATGCTGCTGCTGCTGCTGCAGCTGCTGCAGCTGCTGCTGCTGCTGCA")
print(s1)
print(s2)

print(s1 == s2)
print("ATGC" in s1)

print(s2.counts())

s3 = s2[4:]
print(s3)
print(s3.features)

print(s3.frequencies())

windows = s3.sliding(7)
print(list(windows))


cftr = Sequence.from_fasta_file("test/io/sequence/cftr_gene.fna", record_index=0)
print(cftr.features)
