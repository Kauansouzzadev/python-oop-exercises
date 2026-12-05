from rich import inspect
from salary_calculation import *
from rich.panel import Panel

def main():
    f1 = Horista("Paulo",12,200)
    f1.calc_sal()
    f1.analisar_sal()

    f2 = Mensalista("Richard",9500)
    f2.calc_sal()
    f2.analisar_sal()




if __name__ == "__main__":
    main()
