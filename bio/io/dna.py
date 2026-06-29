from typing import Union, Optional, Tuple
from bio.io.features import Features
from bio.io.sequence import Sequence
from bio.types.types import Molecule

class Dna(Sequence):
    
    def __init__(self,
                 sequence: Union[str, Sequence],
                 name: str = "Unknown",
                 features: Optional[Features] = None,
                 direction: Tuple[int, int] = (5, 3)
    ) -> None:
        if isinstance(sequence, Sequence):
            super().__init__(sequence.sequence, sequence.name, sequence.features)
        else:
            super().__init__(sequence, name, features)
        self.__direction: Tuple[int, int] = direction
        self.__type = Molecule.DNA
        
    @property
    def type(self) -> Molecule:
        return self.__type
    
    def __repr__(self) -> str:
        seq = self.sequence if len(self) < 80 else self.sequence[:40] + "..." + self.sequence[-40:]
        name = self.name if self.name else "Unknown"
        return f"{name}:{self.__direction[0]}'-{seq}-{self.__direction[1]}' [{len(self)}] <{self.__type.value}>"
    
    def complement(self) -> 'Dna':
        complement_map = str.maketrans('ATCG', 'TAGC')
        comp_sequence = self.sequence.translate(complement_map)
        return Dna(comp_sequence, name=self.name + "_comp", features=self.features, direction=(self.__direction[1], self.__direction[0]))
    
    def reverse(self) -> 'Dna':
        rev_sequence = self.sequence[::-1]
        return Dna(rev_sequence, name=self.name + "_rev", features=self.features, direction=(self.__direction[1], self.__direction[0]))