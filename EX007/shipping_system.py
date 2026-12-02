from abc import ABC, abstractmethod

class Transporte(ABC):
    def __init__(self,distancia):
        self.distancia = distancia

    @abstractmethod
    def calcular_frete(self):
        pass


class Moto(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 0.50

    def calcular_frete(self):
        self.frete = self.fator*self.distancia
        return f"{self.frete}"


class Caminhao(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 1.20

    def calcular_frete(self):
        if self.distancia >= 20:
            self.frete = self.fator*self.distancia
            return f"R${self.frete}"
        else:
            self.frete = 0
            return "Distancia mínima: 20km"

class Drone(Transporte):
    def __init__(self,distancia):
        super().__init__(distancia)
        self.fator = 9.50
    def calcular_frete(self):
        if self.distancia <= 10:
            self.frete = self.fator*self.distancia
            return self.frete
        else:
            return "Distancia máxima atingida"




