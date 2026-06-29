import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from bio.io import Dna
from bio.io import Rna
from bio.io import Protein

cftr = Dna.from_fasta_file('test/io/dna/cftr_gene.fna', 0)
cftr.name = "NC_000007.14"
print(cftr)

teo1 = Dna('ATGCATGCATGC', 'ATEO1')
cteo1 = teo1.complement()
cteo1.name = 'CTEO1'
rteo1 = teo1.reverse().complement()
#print(teo1)
#print(rteo1 )
#print(cteo1)

orfs = cftr.orfs(table='SGC0')
s = Rna(orfs[0])
#print(orfs[0])
#print(s)

prt = s.translate(table='SGC0')
#print(prt)
#print(prt.molecular_weight())
#print(prt.total_charge(pH=7))    
#print(prt.charge_density(pH=7))

prt = Protein('MKLSLAGYLSDHSAIKLELRIKNLTQSRSTTWKLNNLLLNKNDEFMSFVETWMKLETIILSKLSQEQKTKHRIFSLIGGN')
print(prt)
print('Aliphatic index:', prt.aliphatic_index())
print('Gravy:', prt.gravy())
print('Isoelectric point:', prt.isoelectric_point())
print('Charge density at pH 7:', prt.charge_density(pH=7))
print('Instabilityt index:', prt.instability_index())


print(prt.globularity_ratio())




rna = Rna('GCGCAAAGUGCAUAGGCUCGCGAU', name='TestRNA')
print(rna.tm())
print(rna.self_dimer_map())