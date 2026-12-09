import config
import movimentacao
import financeiro as fin
import veiculos
from relatorios import mostrar_vagas, mostrar_relatorios, mostrar_faturamento
from relatorios import mostrar_precos, mostrar_comprovante, mostrar_resumo_final, mostrar_veiculos


def mostrar_menu():
    print()
    print("-" * 37)
    print("  SMARTPARK - SISTEMA")
    print("-" * 37)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar a saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("7 - Listar veículos estacionados")
    print("8 - Atualizar dados de um veículo")
    print("0 - Encerrar sistema")
    print("-" * 37)


def ler_opcao():
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        opcao = -1
    return opcao


ocupadas = veiculos.contar_veiculos()
faturamento = config.FATURAMENTO_INICIAL
total_entradas = 0
total_saidas = 0

print("Bem vindo ao SMARTPARK")
print("Horário de funcionamento: ", config.HORARIO_FUINCIONAMENTO)

opcao = -1
while opcao != 0:
    mostrar_menu()
    opcao = ler_opcao()
    print()

    match opcao:
        case 1:
            if movimentacao.tem_vaga(ocupadas):
                modelo = movimentacao.pedir_texto("Modelo do veículo: ")
                placa = movimentacao.pedir_placa("Placa do veículo: ")
                if veiculos.buscar_id_por_placa(placa) is not None:
                    print("Esse veículo já está no estacionamento")
                elif veiculos.inserir_veiculo(modelo, placa):
                    veiculos.salvar_movimentacao("entrada", 0, 0)
                    ocupadas = movimentacao.registrar_entrada(ocupadas)
                    total_entradas = total_entradas + 1
            else:
                print("Estacionamento lotado! Impossível registrar entrada agora.")

        case 2:
            if movimentacao.tem_veiculo(ocupadas):
                placa = movimentacao.pedir_placa("Placa do veículo que está saindo: ")
                id_veiculo = veiculos.buscar_id_por_placa(placa)
                if id_veiculo is None:
                    print("Nenhum veículo encontrado com essa placa")
                else:
                    horas = movimentacao.pedir_horas()
                    valor = fin.calcular_cobranca(horas)
                    if veiculos.deletar_veiculo(id_veiculo):
                        veiculos.salvar_movimentacao("saida", horas, valor)
                        ocupadas = movimentacao.registrar_saida(ocupadas)
                        total_saidas = total_saidas + 1
                        faturamento = fin.somar_faturamento(faturamento, valor)
                        mostrar_comprovante(horas, valor, ocupadas)
            else:
                print("Não tem nenhum veículo estacionado")

        case 3:
            mostrar_vagas(ocupadas)

        case 4:
            mostrar_faturamento(faturamento, total_saidas)

        case 5:
            mostrar_relatorios(total_entradas, total_saidas, ocupadas, faturamento)

        case 6:
            mostrar_precos()

        case 7:
            mostrar_veiculos(veiculos.listar_veiculos())

        case 8:
            placa = movimentacao.pedir_placa("Placa atual do veículo: ")
            id_veiculo = veiculos.buscar_id_por_placa(placa)
            if id_veiculo is None:
                print("Nenhum veículo encontrado com essa placa")
            else:
                novo_modelo = movimentacao.pedir_texto("Novo modelo: ")
                nova_placa = movimentacao.pedir_placa("Nova placa: ")
                if veiculos.atualizar_veiculo(id_veiculo, novo_modelo, nova_placa):
                    print("Veículo atualizado com sucesso")

        case 0:
            print("Sistema encerrado")
            mostrar_resumo_final(total_entradas, total_saidas, faturamento)

        case _:
            print("Opção invalida! Digite um número de 0 à 8")