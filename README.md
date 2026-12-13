# Mapa Sensorial

Sistema de relatos de estímulos sensoriais em locais — **Desafio Computacional: Da ideia à solução (P3)**

## Identificação da equipe

- **Integrantes:**
  - José Henrique Varão Rodrigues
  - Heitor Guinzani de Vasconcelos
  - Lara Jamile Pereira Galvão da Silva
  - Larah Sofia Everton Gomes Rabelo
  - Maria Luiza Teixeira Oliveira
  - Yuri Sousa Alves
- **Curso:** Bacharelado Interdisciplinar em Ciências e Tecnologia
- **Instituição:** Universidade Federal do Maranhão (UFMA)
- **Disciplina:** Fundamentos da Computação
- **Professor:** Rondineli Seba Salomão

**Protótipo:** [`epec.py`](epec.py) — para executar: `python epec.py` (Python 3.10 ou superior, pois usa `match case`; sem bibliotecas externas).

---

## Etapa 1 — Compreensão do problema

### 1.1 Qual problema será resolvido?

A experiência de frequentar um espaço (shopping, biblioteca, escola, restaurante, terminal, ônibus) varia muito de pessoa para pessoa. Para muitas pessoas no espectro autista, barulho intenso, iluminação forte, cheiros marcantes, texturas e temperaturas desconfortáveis influenciam diretamente a experiência de deslocamento e permanência em um local. A falta de informação antecipada torna a atividade imprevisível e desgastante, podendo levar à desistência da visita ou à interrupção da atividade.

**Problema:** a dificuldade de obter informações prévias e organizadas sobre as condições sensoriais de diferentes locais, antes do deslocamento. A proposta não impede ninguém de frequentar um espaço: oferece informação para uma escolha consciente e para o planejamento da visita.

### 1.2 Quem será beneficiado?

- **Diretamente:** pessoas no espectro autista que querem conhecer as características sensoriais de um local antes de ir, além de familiares, acompanhantes e cuidadores que participam do planejamento.
- **Indiretamente:** estabelecimentos, instituições de ensino, espaços culturais, serviços de transporte e gestores públicos, que podem usar os relatos para identificar pontos de melhoria em acessibilidade.

### 1.3 Como a computação pode contribuir?

A computação coleta, organiza e processa relatos de visitantes em categorias padronizadas. O sistema permite cadastrar locais, registrar avaliações, consultar locais e visualizar um **perfil sensorial** calculado a partir dos relatos. As notas viram médias e classificações, e estímulos classificados como altos geram **dicas de preparo**. Assim, observações individuais se transformam em informação estruturada que apoia o planejamento da mobilidade.

---

## Etapa 2 — Pensamento computacional

### 2.1 Decomposição

O problema geral (*permitir que alguém conheça as condições sensoriais de um local antes de visitá-lo*) foi dividido em tarefas menores:

| Tarefa | Função no código |
|---|---|
| Cadastro de locais | `criar_local()` |
| Consulta de locais | `listar_locais()` |
| Registro de relatos | `adicionar_relato()` |
| Cálculo das médias | `calcular_media()` |
| Classificação dos resultados | `classificar_media()` |
| Perfil sensorial completo | `gerar_perfil()`, `mostrar_perfil()` |
| Orientações de preparo | dicionário `DICAS` |
| Resumo geral do ambiente | `resumo_geral()` |
| Manutenção dos cadastros | `atualizar_local()`, `remover_local()` |

### 2.2 Reconhecimento de padrões

- Todo relato tem a mesma estrutura: uma nota para barulho, luz, cheiro, textura e temperatura, mais um comentário opcional.
- Como todos os estímulos usam a mesma escala (1 a 5), o **mesmo procedimento** de cálculo e classificação é aplicado a cada um (por isso o laço `for estimulo in ESTIMULOS`).
- Há uma relação fixa entre *estímulo classificado como alto* e *dica de preparo* (ex.: barulho alto → protetor auricular; luz alta → óculos escuros ou boné).

### 2.3 Abstração

Um local é representado apenas por: **identificador, nome, tipo e lista de relatos**. Cada relato guarda as cinco notas e um comentário.

Ficaram de fora, nesta primeira versão: dimensões, lotação, localização exata, horário, acessibilidade física, clima, etc. Foram escolhidos cinco estímulos relevantes e uma **escala única de 1 a 5**. Para temperatura, a nota representa o **desconforto térmico** (frio ou calor), não graus Celsius.

### 2.4 Estratégia de solução

Protótipo de terminal em Python, com menu interativo. Os dados ficam em **listas e dicionários**; cada local recebe vários relatos, usados para calcular o perfil sensorial. O menu se repete até o usuário escolher sair, e cada opção aciona uma função específica.

---

## Etapa 3 — Representação da solução

### 3.1 Pseudocódigo geral

```text
INÍCIO
  carregar os dados iniciais dos locais
  REPETIR
    apresentar o menu
    receber a opção escolhida
    SE opção = 1: cadastrar um novo local
    SENÃO SE opção = 2: listar os locais cadastrados
    SENÃO SE opção = 3: selecionar um local e registrar um relato sensorial
    SENÃO SE opção = 4:
      selecionar um local
      calcular as médias dos estímulos
      classificar as médias
      apresentar o perfil e as dicas correspondentes
    SENÃO SE opção = 5: localizar e atualizar os dados de um local
    SENÃO SE opção = 6: localizar e remover um local
    SENÃO SE opção = 0: encerrar o programa
    SENÃO: informar que a opção é inválida
  ATÉ que a opção escolhida seja 0
FIM
```

### 3.2 Fluxograma

```mermaid
flowchart TD
    A([Início]) --> B[Carregar dados iniciais]
    B --> C[/Mostrar menu e ler opção/]
    C --> D{Opção}
    D -->|1| E[Cadastrar local]
    D -->|2| F[Listar locais]
    D -->|3| G[Adicionar relato]
    D -->|4| H[Calcular médias, classificar e mostrar perfil e dicas]
    D -->|5| I[Atualizar local]
    D -->|6| J[Remover local]
    D -->|outra| K[/Opção inválida/]
    D -->|0| L([Fim])
    E --> C
    F --> C
    G --> C
    H --> C
    I --> C
    J --> C
    K --> C
```

### 3.3 Entradas, processamento e saídas

| Elemento | Descrição |
|---|---|
| **Entradas** | Nome e tipo do local; notas de 1 a 5 para barulho, luz, cheiro, textura e temperatura; comentário opcional; opção do menu. |
| **Processamento** | Validação das entradas; cadastro, busca, atualização e remoção de locais; inclusão de relatos; cálculo das médias; classificação; contagem de estímulos altos; seleção das dicas. |
| **Saídas** | Lista de locais; mensagens de confirmação ou erro; perfil sensorial com médias e classificações; resumo geral; dicas de preparo; comentários registrados. |

### 3.4 Representação dos dados

Lista de dicionários: cada dicionário é um local, com uma lista interna de relatos.

```python
local = {
    "id": 1,
    "nome": "Shopping Central",
    "tipo": "shopping",
    "relatos": [
        {
            "barulho": 5, "luz": 4, "cheiro": 4,
            "textura": 2, "temperatura": 2,
            "comentario": "Muito cheio aos sábados."
        }
    ]
}
```

A lista guarda vários locais; os dicionários associam cada informação a uma chave (nome, tipo, barulho...); a lista `relatos` permite várias avaliações por local.

### 3.5 Critérios de classificação

| Resultado da média | Classificação |
|---|---|
| Sem relatos | Sem dados |
| Média ≥ 4,0 | Alto |
| 2,5 ≤ média < 4,0 | Moderado |
| Média < 2,5 | Baixo |

Classificação geral, conforme o número de estímulos **altos**:

- **Nenhum:** o local tende a ser tranquilo.
- **1 ou 2:** há estímulos fortes; recomenda-se preparação antes da visita.
- **3 ou mais:** local muito estimulante; considerar visita acompanhada e em horário mais calmo.

> Esses limites são critérios definidos para o protótipo. Não representam avaliação clínica, diagnóstico ou medida universal de conforto sensorial.

---

## Etapa 4 — Implementação / prototipação

Arquivo: [`epec.py`](epec.py). Python puro, em modo texto, sem bibliotecas externas.

### 4.1 Fundamentos computacionais utilizados

**Variáveis, constantes e tipos de dados**

| Tipo | Uso no programa |
|---|---|
| `str` | nomes, tipos de local, comentários, opção do menu |
| `int` | identificadores e notas de 1 a 5 |
| `float` | médias calculadas |
| `list` | conjunto de locais e de relatos de cada local |
| `dict` | locais, relatos, dicas e perfil |
| `tuple` | `ESTIMULOS` (conjunto fixo e imutável) |
| `bool` | variável `executando`, que controla o menu |

Constantes `NOTA_MIN`, `NOTA_MAX`, `LIMITE_ALTO` e `LIMITE_MODERADO` centralizam os valores de validação e classificação.

**Operadores:** aritméticos (soma e divisão no cálculo da média), relacionais (comparação com os limites) e lógicos/encadeados (`not`, `minimo <= int(valor) <= maximo`).

**Condicionais:** `if / elif / else` em `classificar_media()`; `match case` no menu (`main()`) e em `resumo_geral()`.

**Repetição:** `while` mantém o menu ativo e repete a leitura até a entrada ser válida; `for` percorre locais, relatos e estímulos.

**Funções (decomposição no código)**

- Entrada e validação: `ler_texto()`, `ler_inteiro()`
- Dados: `dados_iniciais()`, `proximo_id()`, `buscar_local()`
- Processamento: `calcular_media()`, `classificar_media()`, `gerar_perfil()`, `resumo_geral()`
- Gerenciamento: `criar_local()`, `listar_locais()`, `atualizar_local()`, `remover_local()`
- Relatos e perfil: `adicionar_relato()`, `mostrar_perfil()`
- Interface: `mostrar_menu()`, `main()`

### 4.2 Operações CRUD

| Operação | Função | Finalidade |
|---|---|---|
| Create | `criar_local()` | Cadastrar novo local |
| Read | `listar_locais()` | Consultar locais cadastrados |
| Update | `atualizar_local()` | Alterar nome e tipo de um local |
| Delete | `remover_local()` | Excluir um local |

`adicionar_relato()` também é uma operação de criação, pois acrescenta um relato à lista interna do local.

### 4.3 Validação e boas práticas

- `ler_texto()` impede campos obrigatórios vazios.
- `ler_inteiro()` aceita apenas dígitos dentro do intervalo permitido (notas de 1 a 5).
- `buscar_local()` devolve o local ou `None`, e todas as operações tratam o caso de local inexistente.
- Nomes descritivos, comentários e docstrings.

### 4.4 Relação com a arquitetura de Von Neumann

| Componente | No programa |
|---|---|
| Entrada | `input()` recebe os dados digitados |
| Memória | variáveis, listas, tuplas e dicionários guardam os dados durante a execução |
| Processamento (CPU) | executa busca, cálculo, validação e classificação (ciclo busca–decodificação–execução) |
| Saída | `print()` exibe menus, resultados e dicas |

O código Python é **software**; suas instruções são executadas pelo **hardware** do computador.

### 4.5 Funcionamento esperado

Ao iniciar, o programa carrega dois locais de exemplo (**Shopping Central** e **Biblioteca Municipal**) e exibe o menu. No registro de relato, o usuário escolhe um local e dá uma nota a cada estímulo (comentário opcional). Ao pedir o perfil, o sistema calcula as médias, classifica cada estímulo, mostra um resumo geral e, para os estímulos **altos**, exibe as dicas de preparo e os comentários dos visitantes.

Exemplo de saída para o Shopping Central (opção 4):

```text
=== PERFIL SENSORIAL: Shopping Central (shopping) ===
Baseado em 2 relato(s)

  Barulho      média 4.5  -> ALTO
  Luz          média 4.5  -> ALTO
  Cheiro       média 4.5  -> ALTO
  Textura      média 2.0  -> Baixo
  Temperatura  média 2.5  -> Moderado

Local muito estimulante. Considere ir acompanhado(a) e em horário calmo.

Dicas de preparo:
  - Barulho: Leve protetor auricular ou fone com cancelamento de ruído.
  - Luz: Leve óculos escuros ou boné; prefira horários com menos movimento.
  - Cheiro: Leve um item de cheiro familiar ou máscara; evite praça de alimentação.

Comentários de visitantes:
  * Muito cheio aos sábados.
  * Praça de alimentação é intensa.
```

---

## Etapa 5 — Reflexão crítica

### 5.1 Aprendizados da atividade

O desenvolvimento aplicou os conteúdos da disciplina a uma situação concreta: antes de programar, é preciso compreender o problema, identificar quem será beneficiado e selecionar as informações relevantes. Os quatro pilares do pensamento computacional foram aplicados: a **decomposição** transformou a proposta em funcionalidades, o **reconhecimento de padrões** padronizou relatos e classificações, a **abstração** definiu o que representar nesta versão e os **algoritmos** ordenaram as ações. Na implementação foram exercitados variáveis, tipos de dados, operadores, condicionais, repetição, funções, listas, dicionários, validação de entradas e CRUD.

### 5.2 Limitações da versão atual

- Os dados ficam apenas na memória: novos cadastros e relatos **não são preservados** ao encerrar o programa (sem banco de dados ou arquivo).
- A interação é só pelo terminal, sem interface gráfica ou aplicativo.
- Não há GPS, mapas, geolocalização ou rotas; a relação com mobilidade está no **apoio à escolha e ao planejamento do destino**, não na navegação.
- As avaliações dependem de horário, lotação, condições do ambiente e percepção individual.
- As médias resumem os relatos, mas não garantem que todos terão a mesma experiência.
- As dicas são orientações gerais predefinidas e não substituem as preferências e estratégias de cada pessoa.

### 5.3 Possibilidades de evolução

Banco de dados para persistência; interface acessível para computador e celular; consulta de locais em mapa; data e horário nas avaliações, com filtros; exibição da quantidade de relatos e aviso de perfis com poucos dados; preferências individuais de cada usuário. A coleta e exibição de relatos deve considerar privacidade, consentimento, moderação e proteção contra informações falsas ou ofensivas.

### 5.4 Testemunho individual dos integrantes

#### Integrante 1 — José Henrique Varão Rodrigues

Durante a disciplina, aprendi que a computação vai muito além da programação, pois pode ser utilizada para compreender problemas e desenvolver soluções que contribuam para a sociedade. Conheci os fundamentos do pensamento computacional que ajudam a organizar problemas e encontrar maneiras de resolvê-los. Também desenvolvi conhecimentos em Python podendo agora construir sistemas CRUD. A elaboração do projeto Mapa Sensorial foi importante para colocar esses conhecimentos em prática, pois permitiu perceber como a programação pode ser aplicada a uma necessidade real, contribuindo para a inclusão, a acessibilidade e a qualidade de vida das pessoas no espectro autista. Além disso, aprendi sobre a relação entre hardware e software e sobre o funcionamento básico da arquitetura de Von Neumann. De modo geral, a disciplina contribuiu para desenvolver meu raciocínio lógico, minha capacidade de resolver problemas de forma organizada e compreensão sobre como a tecnologia pode ser utilizada para tantas inovações.

#### Integrante 2 — Heitor Guinzani de Vasconcelos

Fazer esse trabalho me ajudou a entender melhor como a programação pode ser usada para resolver problemas que existem na vida real. Durante o desenvolvimento, percebi que criar um programa não é simplesmente escrever códigos, mas primeiro pensar em um problema e encontrar uma maneira de solucioná-lo. Também consegui colocar em prática alguns conteúdos que aprendemos na disciplina, principalmente em Python, como listas, dicionários, estruturas de repetição e condicionais. Achei interessante como conseguimos transformar uma ideia em um sistema que pode ajudar pessoas autistas a conhecer melhor os ambientes antes de frequentá-los. Mesmo tendo algumas dificuldades durante o desenvolvimento, consegui compreender melhor como cada parte da programação funciona e como elas se conectam para fazer o sistema funcionar.
#### Integrante 3 — Lara Jamile Pereira Galvão da Silva

O que aprendi na disciplina foi bastante sobre programação em Python, desde os conceitos básicos até estruturas de dados como listas e dicionários, que foram essenciais no projeto para guardar os locais e os relatos de cada um. Também aprendi a diferença entre software e hardware e conheci as partes do hardware, como a CPU, a memória e os dispositivos de entrada e saída, e entendi como o código Python (software) é executado pela CPU (hardware). A parte em que tive maior participação foi a organização do trabalho no GitHub. Esses conteúdos foram importantes porque permitiram entender como o Mapa Sensorial funciona por dentro: o programa recebe dados pelo teclado, guarda tudo na memória, processa os dados na CPU e mostra o resultado na tela. Uma dificuldade que encontrei foi entender como os dicionários se conectam com as listas dentro do código e procurei superá-la por meio da releitura do conteúdo estudado e da análise do código do protótipo, testando o programa para ver como cada parte funcionava.

#### Integrante 4 — Larah Sofia Everton Gomes Rabelo

Durante o desenvolvimento da atividade, aprendi que a computação não serve apenas para criar sistemas complexos, mas também para resolver problemas reais e tornar o dia a dia das pessoas mais inclusivo. A parte em que tive maior participação foi na montagem de ideias. Os conteúdos de pensamento computacional, lógica de programação em Python e teoria da computação (como a integração entre hardware e software) foram importantes porque me ajudaram a enxergar como transformar ideias em uma solução prática, no caso, entender como sensores e dispositivos captariam informações sobre barulho ou aglomerações para o sistema processar e indicar caminhos mais tranquilos para pessoas autistas. Uma dificuldade que encontrei foi justamente entender como adaptar algo tão subjetivo, que é a sensibilidade de cada pessoa, para dentro da lógica de um sistema, e procurei superá-la pesquisando mais sobre o tema e quebrando o problema em etapas menores para conseguir definir o que o aplicativo realmente precisava fazer.

#### Integrante 5 — Maria Luiza Teixeira Oliveira

Durante o desenvolvimento da atividade, aprendi que programar vai além de apenas escrever códigos: envolve compreender o problema real de previsibilidade ambiental para pessoas no espectro autista, estruturar informações e transformar relatos dispersos em dados úteis para o planejamento de deslocamentos. A parte em que tive maior participação foi na organização da lógica e na estruturação das funções do protótipo em Python — como o cálculo de médias, a classificação dos estímulos sensoriais e a geração de dicas de preparo —, além de ajudar a definir os critérios e o fluxo do sistema. Os conteúdos de pensamento computacional (decomposição, reconhecimento de padrões, abstração e algoritmos), lógica de programação, estruturas de dados (listas, dicionários, tuplas, strings, inteiros, floats e booleanos), operações CRUD e arquitetura de Von Neumann foram importantes porque permitiram dividir o problema em partes menores, padronizar as notas de 1 a 5 para barulho, luz, cheiro, textura e temperatura, validar entradas e conectar o funcionamento do software aos conceitos de entrada, memória, processamento e saída. Uma dificuldade que encontrei foi lidar com as limitações de um protótipo inicial — como a ausência de persistência em banco de dados ou arquivo ao encerrar o programa, a necessidade de validar corretamente as entradas do usuário e a definição de critérios equilibrados para classificar os estímulos sem pretensão de diagnóstico clínico — e procurei superá-la por meio de validação de dados (com funções dedicadas e verificação de limites), modularização em funções claras e registro explícito das limitações e possibilidades de evolução futura do projeto.  

#### Integrante 6 — Yuri Sousa Alves

Durante o desenvolvimento da atividade, aprendi que a programação pode ser utilizada para resolver problemas reais e ajudar as pessoas no dia a dia. Com o projeto Mapa Sensorial, entendi como a tecnologia pode contribuir para que pessoas com sensibilidade sensorial conheçam melhor os ambientes antes de visitá-los. Minha maior participação foi na organização e no desenvolvimento das funcionalidades do sistema. Os conteúdos de lógica de programação, pensamento computacional, variáveis, condicionais, funções e listas foram importantes para cadastrar locais, registrar avaliações e calcular as médias dos estímulos sensoriais. Uma dificuldade que encontrei foi organizar os dados e fazer as funções trabalharem corretamente. Para superar isso, procurei revisar o código, realizar testes e corrigir os erros encontrados. Com essa experiência, consegui ampliar meus conhecimentos e compreender melhor como aplicar na prática os conteúdos estudados em sala de aula.

---

## Considerações finais

O Mapa Sensorial usa a computação para enfrentar uma dificuldade cotidiana ligada à previsibilidade dos ambientes e ao planejamento da mobilidade. A partir de relatos organizados sobre barulho, luz, cheiro, textura e temperatura, o sistema gera um perfil sensorial simplificado que ajuda o visitante a conhecer o destino antes de sair de casa. Embora seja um protótipo introdutório e sem navegação por mapas, ele estabelece uma base para evoluções e mostra o potencial da tecnologia como instrumento de informação, autonomia e inclusão.
