#Superclasse
class Veiculo:
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem):
        self.marca = marca
        self.modelo = modelo
        self.ano_fabricacao = ano_fabricacao
        self.chassi = chassi
        self.cor = cor
        self.quilometragem = quilometragem
        print(f" Novo veículo cadastrado: {self.marca} {self.modelo}")


#método 1:registrar manutenção
    def registrar_manutencao(self, tipo, custo):
        print(f"  Manutenção registrada para {self.marca} {self.modelo}:")
        print(f"     tipo: {tipo}, custo: R$ {custo:.2f}")

#método 2:exibir informações
    def exibir_informacoes(self, detalhado=False):
        print(f"\n--- Informações: {self.marca} {self.modelo} ---")
        if detalhado:
            print(f"  Ano: {self.ano_fabricacao}")
            print(f"  Chassi: {self.chassi}")
            print(f"  cor: {self.cor}")
            print(f"  Quilometragem: {self.quilometragem:.1f} km")
        else:
            print(f"  quilometragem: {self.quilometragem:.1f} km")



#Subclasses

#Classe Filha 1: CarroPasseio

class CarroPasseio(Veiculo): 
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, numero_portas, tipo_combustivel):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.numero_portas = numero_portas
        self.tipo_combustivel = tipo_combustivel

    def calcular_depreciacao(self, anos_uso, taxa_extra):
        depreciacao = taxa_extra * anos_uso
        print(f"  -> Depreciação calculada (anos: {anos_uso}): R$ {depreciacao:.2f}")

    def exibir_informacoes(self, detalhado=False):
        super().exibir_informacoes(detalhado)
        if detalhado:
            print(f"  numero de portas: {self.numero_portas}")
            print(f"  combustível: {self.tipo_combustivel}")


#Classe filha 2: CaminhaoCarga
class CaminhaoCarga(Veiculo): 
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, capacidade_toneladas, eixos):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.capacidade_toneladas = capacidade_toneladas
        self.eixos = eixos

    def registrar_vistoria(self, motivo, multa=0): 
        print(f"    Vistoria registrada para {self.marca} {self.modelo}:")
        print(f"     motivo: {motivo}")
        if multa > 0:
            print(f"     Multa aplicada: R$ {multa:.2f}")
        else:
            print("     Sem multas.")


    
    def exibir_informacoes(self, detalhado=False):
        super().exibir_informacoes(detalhado)
        if detalhado:
            print(f"  Capacidade: {self.capacidade_toneladas} toneladas")
            print(f"  numero de eixos: {self.eixos}")