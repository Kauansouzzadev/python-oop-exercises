from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel


class Funcionario(ABC):
    def __init__(self,nome = None):
        self.nome = nome
        self.sal_bruto = 0
        self.salario = 0
        self.sal_min = 1612
        self.inss = 7.5
        self.horas_trabalhadas = 0

    @abstractmethod
    def calc_sal(self):
        pass
    def analisar_sal(self):
        pass

class Horista(Funcionario):
    def __init__(self,nome,valor_hora,horas_trabalhadas):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.qtd_hr = horas_trabalhadas
        self.inss = 7.5


    def calc_sal(self):
        self.sal_bruto = self.valor_hora * self.qtd_hr
        self.salario = self.sal_bruto - self.sal_bruto * self.inss / 100


    def analisar_sal(self):
        msg = f"O salário de [blue]{self.nome}[/] [green]{self.__class__.__name__}[/] é de [yellow]R${self.salario-self.inss*self.salario/100:.2f}[/] e corresponde a [blue]{self.salario/self.sal_min:.1f}[/] salários minimos."
        painel = Panel(msg,title="Analise de Salários",width=50)
        print(painel)


class Mensalista(Funcionario):
    def __init__(self,nome,sal_bruto):
        super().__init__(nome)
        self.sal_bruto = sal_bruto


    def calc_sal(self):
        self.salario = self.sal_bruto-self.sal_bruto*self.inss/100

    def analisar_sal(self):
        msg = f"O salário de [blue]{self.nome}[/] [green]{self.__class__.__name__}[/] é de [yellow]R${self.salario:.2f}[/] e corresponde a [blue]{self.salario/self.sal_min:.1f}[/] salários minimos."
        painel = Panel(msg, title="Analise de Salários",width=50)
        print(painel)


