"""
MAPA SENSORIAL - Relatos de estímulos sensoriais em locais
==========================================================
Ajuda pessoas no espectro autista a saber, ANTES de ir a um lugar,
o que esperar em termos de: barulho, luz, cheiro, textura e temperatura.
Aplicação no âmbito de MOBILIDADE (planejar o trajeto e o destino).

ETAPA 3 - REPRESENTAÇÃO DA SOLUÇÃO (pseudocódigo geral)
-------------------------------------------------------
INÍCIO
    carregar dados iniciais (lista de locais)
    REPETIR
        mostrar menu
        ler opção
        ESCOLHA opção
            1: cadastrar local          (Create)
            2: listar locais            (Read)
            3: adicionar relato         (Create em lista interna)
            4: ver perfil sensorial     (Processamento: média + classificação)
            5: atualizar local          (Update)
            6: remover local            (Delete)
            0: sair
    ATÉ opção == 0
FIM

ENTRADAS : nome/tipo do local, notas de 1 a 5 para cada estímulo, comentário
PROCESSAMENTO: média das notas por estímulo -> classificação -> dicas
SAÍDAS   : perfil sensorial do local com alertas e dicas de preparo

MODELO VON NEUMANN (relação com o código):
    - Entrada   -> input() (teclado)
    - Memória   -> variáveis, listas e dicionários (RAM)
    - Processamento (CPU) -> funções de cálculo e classificação
    - Saída     -> print() (tela)
    O programa (SOFTWARE) é carregado na memória e executado
    instrução por instrução (ciclo busca-decodifica-executa) pela CPU (HARDWARE).

ESTRUTURA DE DADOS (abstração de um local):
    local = {
        "id": 1,
        "nome": "Shopping Central",
        "tipo": "shopping",
        "relatos": [ {"barulho": 4, "luz": 5, ..., "comentario": "..."} ]
    }
"""

# ----------------------------------------------------------------------
# 1) CONSTANTES E TIPOS DE DADOS BÁSICOS
# ----------------------------------------------------------------------
ESTIMULOS = ("barulho", "luz", "cheiro", "textura", "temperatura")  # tupla (imutável)
NOTA_MIN = 1   # int
NOTA_MAX = 5   # int
LIMITE_ALTO = 4.0      # float
LIMITE_MODERADO = 2.5  # float

# Dicionário: estímulo -> dica de preparo (reconhecimento de padrão:
# todo estímulo "alto" gera uma dica correspondente)
DICAS = {
    "barulho": "Leve protetor auricular ou fone com cancelamento de ruído.",
    "luz": "Leve óculos escuros ou boné; prefira horários com menos movimento.",
    "cheiro": "Leve um item de cheiro familiar ou máscara; evite praça de alimentação.",
    "textura": "Use roupas confortáveis e leve luvas ou objeto de textura conhecida.",
    "temperatura": "Vá com roupas em camadas e leve água.",
}

# Escala usada nas notas (abstração: 1 a 5 vale para todos os estímulos;
# em "temperatura" a nota mede o DESCONFORTO térmico, frio ou calor).
DESCRICAO_NOTAS = "1 = quase imperceptível ... 5 = muito intenso/desconfortável"


# ----------------------------------------------------------------------
# 2) FUNÇÕES AUXILIARES DE ENTRADA (decomposição: cada função faz 1 coisa)
# ----------------------------------------------------------------------
def ler_texto(mensagem):
    """Lê um texto não vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("  O campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo, maximo):
    """Lê um número inteiro dentro de um intervalo."""
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit() and minimo <= int(valor) <= maximo:
            return int(valor)
        print(f"  Digite um número inteiro entre {minimo} e {maximo}.")


# ----------------------------------------------------------------------
# 3) DADOS INICIAIS (lista de dicionários)
# ----------------------------------------------------------------------
def dados_iniciais():
    """Cria alguns locais de exemplo para o sistema não começar vazio."""
    return [
        {
            "id": 1,
            "nome": "Shopping Central",
            "tipo": "shopping",
            "relatos": [
                {"barulho": 5, "luz": 4, "cheiro": 4, "textura": 2, "temperatura": 2,
                 "comentario": "Muito cheio aos sábados."},
                {"barulho": 4, "luz": 5, "cheiro": 5, "textura": 2, "temperatura": 3,
                 "comentario": "Praça de alimentação é intensa."},
            ],
        },
        {
            "id": 2,
            "nome": "Biblioteca Municipal",
            "tipo": "biblioteca",
            "relatos": [
                {"barulho": 1, "luz": 2, "cheiro": 2, "textura": 1, "temperatura": 2,
                 "comentario": "Ambiente silencioso e calmo."},
            ],
        },
    ]


# ----------------------------------------------------------------------
# 4) PROCESSAMENTO: ABSTRAÇÃO, PADRÕES E CLASSIFICAÇÃO
# ----------------------------------------------------------------------
def calcular_media(relatos, estimulo):
    """Média das notas de um estímulo em todos os relatos (acumulador + laço)."""
    if len(relatos) == 0:
        return 0.0
    soma = 0
    for relato in relatos:
        soma += relato[estimulo]
    return soma / len(relatos)


def classificar_media(media):
    """Transforma um número em categoria (condicionais if / elif / else)."""
    if media == 0:
        return "Sem dados"
    elif media >= LIMITE_ALTO:
        return "ALTO"
    elif media >= LIMITE_MODERADO:
        return "Moderado"
    else:
        return "Baixo"


def gerar_perfil(local):
    """Devolve um dicionário {estímulo: (média, classificação)}."""
    perfil = {}
    for estimulo in ESTIMULOS:
        media = calcular_media(local["relatos"], estimulo)
        perfil[estimulo] = (media, classificar_media(media))
    return perfil


def resumo_geral(perfil):
    """Usa match case para dar um aviso geral conforme o nº de estímulos ALTOS."""
    qtd_altos = 0
    for media, classe in perfil.values():
        if classe == "ALTO":
            qtd_altos += 1

    match qtd_altos:
        case 0:
            return "Local tende a ser tranquilo."
        case 1 | 2:
            return "Local com alguns estímulos fortes. Prepare-se antes de ir."
        case _:
            return "Local muito estimulante. Considere ir acompanhado(a) e em horário calmo."


# ----------------------------------------------------------------------
# 5) CRUD DE LOCAIS (listas e dicionários)
# ----------------------------------------------------------------------
def proximo_id(locais):
    """Gera um id novo: maior id existente + 1."""
    maior = 0
    for local in locais:
        if local["id"] > maior:
            maior = local["id"]
    return maior + 1


def buscar_local(locais, id_local):
    """Procura um local pelo id. Devolve o dicionário ou None."""
    for local in locais:
        if local["id"] == id_local:
            return local
    return None


def criar_local(locais):  # CREATE
    nome = ler_texto("Nome do local: ")
    tipo = ler_texto("Tipo (ex.: shopping, escola, ônibus, parque): ")
    novo = {"id": proximo_id(locais), "nome": nome, "tipo": tipo, "relatos": []}
    locais.append(novo)
    print(f"  Local '{nome}' cadastrado com id {novo['id']}.")


def listar_locais(locais):  # READ
    if len(locais) == 0:
        print("  Nenhum local cadastrado.")
        return
    print("\n  ID | Local (tipo) - nº de relatos")
    for local in locais:
        print(f"  {local['id']:>2} | {local['nome']} ({local['tipo']}) - "
              f"{len(local['relatos'])} relato(s)")


def atualizar_local(locais):  # UPDATE
    listar_locais(locais)
    local = buscar_local(locais, ler_inteiro("ID do local a atualizar: ", 1, 9999))
    if local is None:
        print("  Local não encontrado.")
        return
    local["nome"] = ler_texto(f"Novo nome [{local['nome']}]: ")
    local["tipo"] = ler_texto(f"Novo tipo [{local['tipo']}]: ")
    print("  Local atualizado.")


def remover_local(locais):  # DELETE
    listar_locais(locais)
    local = buscar_local(locais, ler_inteiro("ID do local a remover: ", 1, 9999))
    if local is None:
        print("  Local não encontrado.")
        return
    locais.remove(local)
    print(f"  Local '{local['nome']}' removido.")


# ----------------------------------------------------------------------
# 6) RELATOS E PERFIL SENSORIAL
# ----------------------------------------------------------------------
def adicionar_relato(locais):
    listar_locais(locais)
    local = buscar_local(locais, ler_inteiro("ID do local: ", 1, 9999))
    if local is None:
        print("  Local não encontrado.")
        return

    print(f"\n  Notas de {NOTA_MIN} a {NOTA_MAX} ({DESCRICAO_NOTAS})")
    relato = {}
    for estimulo in ESTIMULOS:  # laço evita repetir 5 vezes o mesmo código
        relato[estimulo] = ler_inteiro(f"  {estimulo.capitalize()}: ", NOTA_MIN, NOTA_MAX)
    relato["comentario"] = input("  Comentário (opcional): ").strip()

    local["relatos"].append(relato)
    print("  Relato registrado. Obrigado por ajudar a comunidade!")


def mostrar_perfil(locais):
    listar_locais(locais)
    local = buscar_local(locais, ler_inteiro("ID do local: ", 1, 9999))
    if local is None:
        print("  Local não encontrado.")
        return

    perfil = gerar_perfil(local)
    print(f"\n=== PERFIL SENSORIAL: {local['nome']} ({local['tipo']}) ===")
    print(f"Baseado em {len(local['relatos'])} relato(s)\n")

    for estimulo, (media, classe) in perfil.items():
        print(f"  {estimulo.capitalize():<12} média {media:.1f}  -> {classe}")

    print("\n" + resumo_geral(perfil))

    dicas_dadas = False
    for estimulo, (media, classe) in perfil.items():
        if classe == "ALTO":
            if not dicas_dadas:
                print("\nDicas de preparo:")
                dicas_dadas = True
            print(f"  - {estimulo.capitalize()}: {DICAS[estimulo]}")

    comentarios = [r["comentario"] for r in local["relatos"] if r["comentario"] != ""]
    if comentarios:
        print("\nComentários de visitantes:")
        for c in comentarios:
            print(f"  * {c}")


# ----------------------------------------------------------------------
# 7) FLUXO PRINCIPAL (menu)
# ----------------------------------------------------------------------
def mostrar_menu():
    print("\n===== MAPA SENSORIAL =====")
    print("1 - Cadastrar local")
    print("2 - Listar locais")
    print("3 - Adicionar relato sensorial")
    print("4 - Ver perfil sensorial de um local")
    print("5 - Atualizar local")
    print("6 - Remover local")
    print("0 - Sair")


def main():
    locais = dados_iniciais()
    executando = True

    while executando:
        mostrar_menu()
        opcao = input("Escolha: ").strip()

        match opcao:
            case "1":
                criar_local(locais)
            case "2":
                listar_locais(locais)
            case "3":
                adicionar_relato(locais)
            case "4":
                mostrar_perfil(locais)
            case "5":
                atualizar_local(locais)
            case "6":
                remover_local(locais)
            case "0":
                print("Até logo!")
                executando = False
            case _:
                print("  Opção inválida.")


if __name__ == "__main__":
    main()
