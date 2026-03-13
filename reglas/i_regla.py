from abc import ABC, abstractmethod

class IRegla(ABC):
    @abstractmethod
    def evaluar(self, solicitud):
        pass
