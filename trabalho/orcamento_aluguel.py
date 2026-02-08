import csv

# FUNÇÕES DE VALIDAÇÃO

def ler_quartos():
    while True:
        try:
            q = int(input("Quantos quartos (1 ou 2)? "))
            if q in [1, 2]:
                return q
            else:
                print("❌ Opção inválida — só é permitido 1 ou 2 quartos.")
        except:
            print("Digite um número válido.")


def ler_parcelas():
    while True:
        try:
            p = int(input("Parcelar contrato em até 5x: "))
            if 1 <= p <= 5:
                return p
            else:
                print("❌ Digite um número entre 1 e 5.")
        except:
            print("Digite um número válido.")


def ler_sn(msg):
    while True:
        r = input(msg).lower()
        if r in ["s", "n"]:
            return r == "s"
        print("Digite apenas s ou n.")


def ler_vagas():
    while True:
        try:
            v = int(input("Quantas vagas? "))
            if v >= 0:
                return v
            else:
                print("Digite um número válido.")
        except:
            print("Digite um número válido.")

# CLASSES (OO)

class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor_base = 0
        self.valor_final = 0

    def calcular_base(self):
        if self.tipo == "apartamento":
            self.valor_base = 700
        elif self.tipo == "casa":
            self.valor_base = 900
        elif self.tipo == "estudio":
            self.valor_base = 1200


class Apartamento(Imovel):
    def __init__(self, quartos, garagem, possui_criancas):
        super().__init__("apartamento")
        self.quartos = quartos
        self.garagem = garagem
        self.possui_criancas = possui_criancas

    def calcular(self):
        self.calcular_base()
        total = self.valor_base

        if self.quartos == 2:
            total += 200

        if self.garagem:
            total += 300

        # desconto se NÃO possui crianças
        if not self.possui_criancas:
            total *= 0.95

        self.valor_final = total
        return total


class Casa(Imovel):
    def __init__(self, quartos, garagem):
        super().__init__("casa")
        self.quartos = quartos
        self.garagem = garagem

    def calcular(self):
        self.calcular_base()
        total = self.valor_base

        if self.quartos == 2:
            total += 250

        if self.garagem:
            total += 300

        self.valor_final = total
        return total


class Estudio(Imovel):
    def __init__(self, vagas):
        super().__init__("estudio")
        self.vagas = vagas

    def calcular(self):
        self.calcular_base()
        total = self.valor_base

        if self.vagas >= 2:
            total += 250
            if self.vagas > 2:
                total += (self.vagas - 2) * 60

        self.valor_final = total
        return total


class Contrato:
    def __init__(self):
        self.valor = 2000

    def parcelar(self, parcelas):
        return self.valor / parcelas

# CSV

def gerar_csv(nome_cliente, tipo, valor_mensal):
    with open("parcelas_aluguel.csv", "w", newline="", encoding="utf-8") as arq:
        writer = csv.writer(arq)
        writer.writerow(["Cliente", "Tipo Imóvel", "Mês", "Valor Aluguel"])

        for mes in range(1, 13):
            writer.writerow([nome_cliente, tipo, mes, f"{valor_mensal:.2f}"])

# MENU PRINCIPAL

def menu():
    print("\n========== IMOBILIÁRIA R.M ==========")
    print("GERADOR DE ORÇAMENTO DE ALUGUEL")
    print("------------------------------------")

    nome_cliente = input("Nome do cliente: ")

    print("\n1 - Apartamento")
    print("2 - Casa")
    print("3 - Estudio")

    opcao = input("Escolha o tipo de imóvel: ")

    # APARTAMENTO
    if opcao == "1":
        quartos = ler_quartos()
        garagem = ler_sn("Possui garagem? (s/n): ")
        possui_criancas = ler_sn("Possui crianças? (s/n): ")
        imovel = Apartamento(quartos, garagem, possui_criancas)

    # CASA
    elif opcao == "2":
        quartos = ler_quartos()
        garagem = ler_sn("Possui garagem? (s/n): ")
        imovel = Casa(quartos, garagem)

    # ESTUDIO
    elif opcao == "3":
        vagas = ler_vagas()
        imovel = Estudio(vagas)

    else:
        print("❌ Opção inválida.")
        return

    # CÁLCULO
    valor_mensal = imovel.calcular()
    valor_anual = valor_mensal * 12

    contrato = Contrato()
    parcelas = ler_parcelas()
    valor_parcela = contrato.parcelar(parcelas)

    # RESULTADO
    print("\n========== RESULTADO ==========")
    print(f"Cliente: {nome_cliente}")
    print(f"Tipo de imóvel: {imovel.tipo}")
    print(f"Aluguel mensal: R$ {valor_mensal:.2f}")
    print(f"Total anual (12 meses): R$ {valor_anual:.2f}")
    print(f"Contrato: R$ 2000.00")
    print(f"Parcelamento contrato: {parcelas}x de R$ {valor_parcela:.2f}")

    gerar_csv(nome_cliente, imovel.tipo, valor_mensal)
    print("✅ CSV gerado com 12 meses do aluguel.")

# EXECUÇÃO

menu()