from typing import List

class Features:
    
    def __init__(self, name:str='', location:str='') -> None:
        self.__name = name
        self.__location = location
        self.__data:List[tuple[str, str]] = []
        
    @property
    def name(self) -> str:
        return self.__name

    @property
    def location(self) -> str:
        return self.__location
    
    def add(self, qualifier:str, values:str) -> None:
        self.__data.append((qualifier, values))
    
    def qualifiers(self) -> List[str]:
        return [qualifier for qualifier, _ in self.__data]
    
    def get_values(self, qualifier:str) -> List[str]:
        return [values for q, values in self.__data if q == qualifier]
    
    def search(self, qualifier:str) -> bool:
        return any((q, values) for q, values in self.__data if q == qualifier)
    
    def __repr__(self) -> str:
        return f"Feature(name={self.__name}, location={self.__location}, data={self.__data})"
    
    
    