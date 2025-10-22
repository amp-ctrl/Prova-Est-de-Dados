# superclasse: 
A superclasse chamada Veiculo define todos os atributos e métodos que 
são comuns a qualquer veículo (ex: marca, modelo, ano, quilometragem, etc.).

# subclasses
As subclasses CarroPasseio e CaminhaoCarga herdam tudo 
da classe Veiculo. Elas então adicionam seus próprios atributos.

# exibir_informacoes():
O método exibir_informacoes() existe tanto na classe Veiculo quanto nas 
classes CarroPasseio e CaminhaoCarga.

Quando chamamos meu_carro.exibir_informacoes(detalhado=True), ele executa 
a versão do método que está dentro da classe CarroPasseio (mostrando portas e combustível).

Quando chamamos meu_caminhao.exibir_informacoes(detalhado=True), ele executa a versão do 
método que está dentro da classe CaminhaoCarga (mostrando capacidade e eixos).

# encapsulamento:
Cada classe "empacota" seus próprios dados (atributos) e suas ações (métodos). O objeto meu_carro, por exemplo, é responsável por guardar seus próprios dados (marca, modelo, cor) e sabe como executar suas próprias ações (registrar_manutencao(), calcular_depreciacao()).