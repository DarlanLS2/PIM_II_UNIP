import datetime
import time

# Lista que armazena todos os pedidos registrados durante a execução.
pedidos = []

# Códigos ANSI utilizados para colorir a saída do terminal.
azul_claro = "\033[38;5;45m"
amarelo = "\033[38;5;178m"
red = "\033[38;5;196m"
reset = "\033[0m"


# Limpa completamente a tela do terminal, tipo um clear do linux.
def limpar_tela():
    print("\033[2J\033[H", end="")


# Restaura a cor padrão do terminal.
def resetar_cor():
    print(f"{reset}", end="")


# Exibe o menu principal do sistema.
def mostrar_menu():
    print()
    print(" ┌───────────────────────────────────────┐")
    print(" │                MENU                   │")
    print(" └───────────────────────────────────────┘")
    print(f"  Registrar pedido                    {azul_claro}[1]{reset}")
    print(f"  Calcular Troco                      {azul_claro}[2]{reset}")
    print(f"  Registrar pedido e calcular troco   {azul_claro}[3]{reset}")
    print(f"  Ver pedidos                         {azul_claro}[4]{reset}")
    print(f"  Fechar caixa                        {azul_claro}[5]{reset}")
    print(f"  Sair                                {azul_claro}[0]{reset}")
    print()


# Solicita uma opção do menu e garante que o valor seja válido.
def obter_escolha():
    while True:
        escolha = input(f"  Escolha : {azul_claro}")
        resetar_cor()

        try:
            valor = int(escolha)

            if valor not in [0, 1, 2, 3, 4, 5]:
                raise ValueError("Opção inválida")

            return valor
        except ValueError:
            print(f"  {red}Escolha Invalida.{reset}")
            print("  Digite um numero correspondente a um das opções")
            time.sleep(1.3)
            apagar_linha_acima(3)


# Imprime linhas para separar seções da interface.
def printar_linha_pontilhada(tipo):
    if tipo == "topo":
        print("  ⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥")
        print()

    if tipo == "neutro":
        print("  ⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥")

    if tipo == "base":
        print()
        print("  ⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥⏥")


# Remove uma quantidade específica de linhas já exibidas no terminal.
def apagar_linha_acima(quant_linhas):
    for x in range(quant_linhas):
        print("\033[1A", end="")
        print("\033[2K", end="")
        print("\r", end="")


# Solicita o método de pagamento até que um valor válido seja informado.
def obter_metodo_pagamento():
    while True:
        metodo = input(f"  Metodo de pagamento [pix/debito/credito/dinheiro] : {azul_claro}")
        resetar_cor()

        if metodo == "pix":
            return metodo

        if metodo == "debito":
            return metodo

        if metodo == "credito":
            return metodo

        if metodo == "dinheiro":
            return metodo

        print(f"  {red}Metodo Invalido.{reset} Escreva um metodo valido...")
        time.sleep(1)
        apagar_linha_acima(2)


# Solicita o valor do pedido até que um valor válido seja informado.
def obter_valor_pedido():
    while True:
        valor_pedido = input(f"  Valor do pedido : R$ {azul_claro}")
        resetar_cor()

        try:
            valor = float(valor_pedido)
            return valor
        except ValueError:
            print(f"  {red}Valor Invalido.{reset}")
            print("  O valor deve ser um numero e para decimais usar '.'e não ','.")
            time.sleep(1.3)
            apagar_linha_acima(3)


# Solicita o valor do pedido até que um valor válido seja informado.
def obter_valor_pago():
    while True:
        valor_pago = input(f"  Valor pago : R$ {azul_claro}")
        resetar_cor()

        try:
            valor = float(valor_pago)
            return valor
        except ValueError:
            print("  Valor Invalido.")
            print("  O valor deve ser um numero e para decimais usar '.'e não ','.")
            time.sleep(1.3)
            apagar_linha_acima(3)


# Registra um pedido na lista de pedidos.
def registrar_pedido():
    print(f"  {amarelo}Registro de Pedido ↴{reset}")
    print("")
    id = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    data_pedido = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    metodo_pagamento = obter_metodo_pagamento()
    valor_pedido = obter_valor_pedido()

    pedidos.append({
        "id": id,
        "metodo": metodo_pagamento,
        "valor": valor_pedido,
        "data": data_pedido
    })


# Calcula o troco
def calcular_troco():
    print(f"  {amarelo}Calculo do Troco ↴{reset}")
    print("")
    valor_pedido = obter_valor_pedido()
    valor_pago = obter_valor_pago()
    troco = valor_pago - valor_pedido

    print(f"  Troco : R$ {azul_claro}{troco:.2f}")
    resetar_cor()


# Registra um pedido e calcula o troco na mesma operação.
def registrar_pedido_e_calcular_troco():
    print(f"  {amarelo}Registro do Pedido e Calculo do Troco ↴{reset}")
    print("")
    id = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    data_pedido = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    metodo_pagamento = obter_metodo_pagamento()
    valor_pedido = obter_valor_pedido()
    valor_pago = obter_valor_pago()
    troco = valor_pago - valor_pedido

    print(f"  Troco : R$ {azul_claro}{troco:.2f}")
    resetar_cor()

    pedidos.append({
        "id": id,
        "metodo": metodo_pagamento,
        "valor": valor_pedido,
        "data": data_pedido
    })


# Exibe todos os pedidos registrados.
def mostrar_pedidos():
    print(f"  {amarelo}Pedidos ↴{reset}")
    print("")

    for pedido in pedidos:
        print("  ID: ", pedido["id"])
        print("  Metodo: ", pedido["metodo"])
        print("  Valor: ", pedido["valor"])
        print("  Data: ", pedido["data"])
        print()


# Realiza o fechamento de caixa organizando os valores
# por método de pagamento e calculando o total geral.
def fechar_caixa():
    print(f"  {amarelo}Fechamento de Caixa ↴{reset}")
    print("")

    dinheiro = 0
    credito = 0
    debito = 0
    pix = 0
    total = 0

    for pedido in pedidos:
        total += pedido["valor"]

        if pedido["metodo"] == "dinheiro":
            dinheiro += pedido["valor"]

        elif pedido["metodo"] == "credito":
            credito += pedido["valor"]

        elif pedido["metodo"] == "debito":
            debito += pedido["valor"]

        else:
            pix += pedido["valor"]

    print("  Dinheiro: R$", dinheiro)
    print("  Credito: R$", credito)
    print("  Debito: R$", debito)
    print("  Pix: R$", pix)
    print()
    print("  Total: R$", total)


# Loop principal da aplicação.
def main():
    escolha = 1
    limpar_tela()

    while escolha != 0:
        mostrar_menu()
        escolha = obter_escolha()

        print()

        if escolha == 1:
            printar_linha_pontilhada("topo")
            registrar_pedido()
            printar_linha_pontilhada("base")

        elif escolha == 2:
            printar_linha_pontilhada("topo")
            calcular_troco()
            printar_linha_pontilhada("base")

        elif escolha == 3:
            printar_linha_pontilhada("topo")
            registrar_pedido_e_calcular_troco()
            printar_linha_pontilhada("base")

        elif escolha == 4:
            printar_linha_pontilhada("topo")
            mostrar_pedidos()
            printar_linha_pontilhada("neutro")

        elif escolha == 5:
            printar_linha_pontilhada("topo")
            fechar_caixa()
            printar_linha_pontilhada("base")


# Roda a aplicação
main()
