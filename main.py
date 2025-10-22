from Veiculo import Veiculo, CarroPasseio, CaminhaoCarga

print("- Cadastrando frota -")

meu_carro = CarroPasseio(
    marca= "fiat",
    modelo= "uno",
    ano_fabricacao= 2019,
    chassi= "9BD...ABC",
    cor= "prata",
    quilometragem= 55000.0,
    numero_portas= 4,
    tipo_combustivel=" flex"
)

meu_caminhao = CaminhaoCarga(
    marca= "volvo",
    modelo= "fh 540",
    ano_fabricacao= 2021,
    chassi= "4VC...DEF",
    cor="vvermelho",
    quilometragem= 210000.0,
    capacidade_toneladas= 30.0,
    eixos= 9
)

print("\n- Operações diárias -")

meu_carro.registrar_manutencao("Troca de óleo e filtro", 280.00)
meu_carro.calcular_depreciacao(anos_uso=3, taxa_extra=1200)


meu_caminhao.registrar_manutencao("Troca de pneus (eixo traseiro)", 5200.00)
meu_caminhao.registrar_vistoria("Verificação de freios", multa=0)


print("\n- Relatórios da frota (Demonstração do polimorfismo) -")


print("\n- Relatório simples -")
meu_carro.exibir_informacoes()
meu_caminhao.exibir_informacoes()


print("\n - Relatório detalhado -")
meu_carro.exibir_informacoes(detalhado= True)
meu_caminhao.exibir_informacoes(detalhado= True)