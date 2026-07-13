# Preenchedor de Formulário de Candidatura 🤖

Bot de RPA (Robotic Process Automation) desenvolvido em Python que automatiza o preenchimento e envio de formulários de candidatura a partir de uma base de dados de candidatos em CSV, utilizando Selenium WebDriver para controlar o navegador.

Projeto desenvolvido como parte de um portfólio de automação/RPA, com foco em arquitetura em camadas, boas práticas de código e rastreabilidade de execução via logs.

---

## 📋 Índice

- [Sobre o projeto](#-sobre-o-projeto)
- [Demonstração](#-demonstração)
- [Arquitetura](#-arquitetura)
- [Tecnologias utilizadas](#-tecnologias-utilizadas)
- [Estrutura de pastas](#-estrutura-de-pastas)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação — passo a passo](#-instalação--passo-a-passo)
- [Como usar](#-como-usar)
- [Configurações disponíveis](#-configurações-disponíveis)
- [Logs e rastreabilidade](#-logs-e-rastreabilidade)
- [Decisões técnicas e trade-offs](#-decisões-técnicas-e-trade-offs)
- [Possíveis melhorias futuras](#-possíveis-melhorias-futuras)
- [Aviso de uso ético](#-aviso-de-uso-ético)

---

<a id="sobre-o-projeto"></a>
## 🎯 Sobre o projeto

Este bot resolve um problema comum de RPA: **preenchimento repetitivo de formulários web**. A partir de uma planilha (CSV) com dados de candidatos, o bot:

1. Lê os dados de cada candidato;
2. Abre o formulário de candidatura no navegador;
3. Preenche todos os campos automaticamente;
4. Envia o formulário;
5. Confirma se o envio foi bem-sucedido;
6. Registra cada etapa em um arquivo de log.

O formulário-alvo é um HTML local, criado propositalmente para este projeto (mais detalhes em [Decisões técnicas](#-decisões-técnicas-e-trade-offs)).

<a id="demonstração"></a>
## 🎬 Demonstração

Ao executar o projeto, o navegador Chrome abre automaticamente, preenche cada campo do formulário com uma pequena pausa visual entre as ações (para facilitar o acompanhamento), envia a candidatura e confirma a mensagem de sucesso antes de seguir para o próximo candidato.

<a id="arquitetura"></a>
## 🏗 Arquitetura

O projeto segue uma **arquitetura em camadas**, separando responsabilidades claramente:

```
┌──────────────────────────────────────────────┐
│                  main.py                     │
│         (orquestração + logging)             │
└─────────────┬────────────────┬───────────────┘
│             │                │
┌─────────────▼────┐   ┌───────▼──────────────┐
│ leitor_dados.py  │   │ automacao_formulario │
│ (camada de dados)│   │ (camada de automação)│
└──────────┬───────┘   └─────────┬────────────┘
│          │                     │
┌──────────▼────────┐  ┌─────────▼────────┐
│ candidatos.csv    │  │  Selenium /      │
│  (fonte de dados) │  │  formulario.html │
└───────────────────┘  └──────────────────┘
▲
│
┌──────┴────────┐
│   config.py   │
│(configurações)│
└───────────────┘
```

**Princípios aplicados:**
- **Separação de responsabilidades (SRP):** cada módulo tem uma única razão para mudar — leitura de dados, automação do navegador e configuração são independentes entre si.
- **Injeção de dependência:** a classe `AutomacaoFormulario` recebe o `driver` já configurado, em vez de criá-lo internamente, facilitando testes e reuso.
- **Configuração centralizada:** caminhos, tempos de espera e flags (como modo headless) ficam em um único arquivo (`config.py`), evitando "números mágicos" espalhados pelo código.
- **Fail fast / validação antecipada:** erros como arquivo CSV inexistente são detectados e sinalizados imediatamente, com mensagens claras.
- **Rastreabilidade:** toda execução gera log com timestamp, nível de severidade e resultado por candidato — essencial em qualquer automação de produção.

<a id="tecnologias-utilizadas"></a>
## 🛠 Tecnologias utilizadas

| Tecnologia | Função no projeto |
|---|---|
| **Python 3.10+** | Linguagem principal |
| **Selenium WebDriver** | Automação e controle do navegador Chrome |
| **pandas** | Leitura e manipulação dos dados do CSV |
| **logging** (biblioteca padrão) | Registro estruturado de execução |
| **pathlib** (biblioteca padrão) | Manipulação de caminhos de arquivo multiplataforma |
| **HTML/CSS/JavaScript** | Formulário de teste utilizado como alvo da automação |

<a id="estrutura-de-pastas"></a>
## 📁 Estrutura de pastas

```
preenchedor_candidatura/
│
├── data/
│   └── candidatos.csv              # Base de dados dos candidatos a inscrever
│
├── formulario/
│   └── formulario.html             # Formulário de candidatura (alvo da automação)
│
├── src/
│   ├── init.py
│   ├── config.py                   # Configurações centralizadas (caminhos, Selenium)
│   ├── leitor_dados.py             # Camada de dados: leitura do CSV
│   └── automacao_formulario.py     # Camada de automação: interação com o Selenium
│
├── logs/
│   └── execucao.log                # Gerado automaticamente a cada execução
│
├── main.py                         # Ponto de entrada / orquestrador
├── requirements.txt                # Dependências do projeto
└── README.md
```

<a id="pré-requisitos"></a>
## ✅ Pré-requisitos

Antes de começar, você precisa ter instalado:

- Python 3.10 ou superior
- Google Chrome (o Selenium gerencia o driver automaticamente a partir da versão 4.6, sem necessidade de download manual)
- Git (para clonar o repositório)

Para verificar sua versão do Python:
```bash
python --version
```

<a id="instalação--passo-a-passo"></a>
## 🚀 Instalação — passo a passo

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/preenchedor_candidatura.git
cd preenchedor_candidatura
```

### 2. Crie um ambiente virtual (recomendado)

Isolar as dependências do projeto evita conflitos com outros projetos Python na sua máquina.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Você saberá que o ambiente virtual está ativo quando o terminal mostrar `(venv)` no início da linha.

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Verifique a estrutura de dados

Confirme que o arquivo `data/candidatos.csv` existe e contém os candidatos que você deseja processar, seguindo o formato:

```csv
nome,email,telefone,cargo_desejado,anos_experiencia,linkedin
Ana Silva,ana.silva@email.com,48999990001,Desenvolvedor Backend,2,linkedin.com/in/anasilva
```

> A coluna `linkedin` é opcional — pode ficar vazia.

### 5. Execute o bot

```bash
python main.py
```

O Chrome deve abrir automaticamente, preencher e enviar a candidatura de cada pessoa listada no CSV, um por vez.

<a id="como-usar"></a>
## ▶️ Como usar

Para candidatar novas pessoas, basta editar `data/candidatos.csv` e adicionar novas linhas — **não é necessário alterar nenhum código**. Essa separação entre dados e lógica é intencional: o mesmo bot serve para qualquer volume de candidatos, sem precisar tocar em `main.py` ou nas camadas de automação.

Para acompanhar o progresso durante a execução, observe:
- O navegador abrindo e preenchendo os campos visualmente;
- As mensagens no terminal (nível `INFO`/`WARNING`);
- O arquivo `logs/execucao.log`, gerado/atualizado a cada execução.

<a id="configurações-disponíveis"></a>
## ⚙️ Configurações disponíveis

Todas as configurações do projeto ficam centralizadas em `src/config.py`:

| Constante | Descrição | Valor padrão |
|---|---|---|
| `MODO_HEADLESS` | Se `True`, o Chrome roda sem interface visível (útil para servidores/CI) | `False` |
| `TEMPO_ESPERA_PADRAO` | Tempo (segundos) que o Selenium aguarda um elemento aparecer antes de desistir | `10` |
| `TEMPO_VISUALIZACAO` | Pausa (segundos) entre o preenchimento de cada campo, para acompanhamento visual | `0.8` |
| `CAMINHO_CSV` | Caminho para o arquivo de candidatos | `data/candidatos.csv` |
| `CAMINHO_FORMULARIO` | Caminho para o formulário HTML alvo | `formulario/formulario.html` |
| `CAMINHO_LOG` | Caminho do arquivo de log | `logs/execucao.log` |

<a id="logs-e-rastreabilidade"></a>
## 📝 Logs e rastreabilidade

Toda execução é registrada em `logs/execucao.log` e simultaneamente exibida no terminal, no formato:

```
2026-07-13 15:42:01 | INFO | Iniciando execução do bot de candidaturas.
2026-07-13 15:42:01 | INFO | 3 candidato(s) carregado(s) do CSV.
2026-07-13 15:42:03 | INFO | Candidatando: Ana Silva...
2026-07-13 15:42:05 | INFO | Candidatura de 'Ana Silva' enviada com sucesso.
2026-07-13 15:42:07 | WARNING | Falha ao confirmar candidatura de 'Bruno Costa'.
2026-07-13 15:42:10 | INFO | Execução finalizada. Sucesso: 2 | Falhas: 1
```

Isso permite auditar exatamente quais candidaturas foram enviadas com sucesso e quais falharam, sem precisar reproduzir a execução — um requisito básico em qualquer automação usada em ambiente real.

<a id="decisões-técnicas-e-trade-offs"></a>
## 🧠 Decisões técnicas e trade-offs

**Por que um formulário HTML local em vez de automatizar um site real de vagas?**
Automatizar plataformas reais (LinkedIn, Gupy, etc.) é problemático por três motivos: (1) a estrutura da página muda com frequência, quebrando os seletores; (2) a maioria dessas plataformas proíbe automação em seus termos de uso; (3) frequentemente possuem captchas e detecção de bots. Para fins de portfólio, um formulário de teste controlado demonstra a técnica de forma reproduzível, sem depender de terceiros — qualquer pessoa que clonar o repositório consegue rodar o projeto do zero.

**Por que `WebDriverWait` (espera explícita) em vez de apenas `implicitly_wait`?**
A espera implícita é global e passiva. Para confirmar um resultado específico (o aparecimento da mensagem de sucesso), usar uma espera explícita com `WebDriverWait` + `expected_conditions` é mais preciso e evita falsos positivos — o bot só considera a candidatura bem-sucedida se realmente verificar a confirmação na tela.

**Por que separar `leitor_dados.py` de `automacao_formulario.py`?**
Se amanhã a fonte de dados mudar de CSV para uma API ou banco de dados, apenas `leitor_dados.py` precisaria ser alterado — a camada de automação permanece intacta, pois depende apenas do formato final (lista de dicionários), não da origem dos dados.

<a id="possíveis-melhorias-futuras"></a>
## ⚙️ Possíveis melhorias futuras

- [ ] Suporte a múltiplas fontes de dados (Excel, banco de dados, API)
- [ ] Tratamento de retry automático em caso de falha de confirmação
- [ ] Geração de relatório final em Excel/CSV com o resumo das candidaturas
- [ ] Testes automatizados (pytest) para a camada de leitura de dados
- [ ] Suporte a variáveis de ambiente (.env) para configurações sensíveis
- [ ] Modo headless com screenshot automático em caso de falha, para debug

<a id="aviso-de-uso-ético"></a>
## ⚠️ Aviso de uso ético

Este projeto foi desenvolvido **exclusivamente para fins educacionais e de portfólio**, utilizando um formulário HTML local criado especificamente para essa finalidade. Ele **não automatiza nenhuma plataforma real de vagas** e não deve ser adaptado para esse fim sem antes verificar os termos de uso da plataforma em questão, já que a automação de sites de terceiros sem autorização pode violar políticas de uso e, em alguns casos, legislações aplicáveis.

---

Desenvolvido por Davi como parte de um portfólio de projetos de automação em Python.
