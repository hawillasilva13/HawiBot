# HawiBot — Recepcionista virtual inteligente

Projeto demonstrativo de Engenharia de Inteligência Artificial para automatizar a orientação inicial no atendimento de uma clínica fictícia, por meio de classificação de intenções em português.

O HawiBot combina Machine Learning supervisionado, processamento de linguagem natural (NLP), regras de conversação e gerenciamento de estado. A interface web principal foi desenvolvida com HTML, CSS e JavaScript, integrada ao backend em Python.

> **Uso exclusivamente demonstrativo.** Não acessa prontuários, resultados reais, agendas ou dados de pacientes. Não realiza consultas ou cancelamentos reais e não fornece orientações médicas. Não insira dados pessoais ou sensíveis.

## Funcionalidades

- Classificação de mensagens em nove categorias: agendamento, consulta de agendamento, cancelamento de consulta, cancelamento de exame, status de exame, localização, horário, saudação e assuntos fora do escopo.
- Respostas administrativas predefinidas selecionadas pela intenção.
- Solicitação de esclarecimento quando a estimativa do classificador fica abaixo do limiar de 40%.
- Tratamento básico de ambiguidades e algumas negações.
- Memória contextual limitada ao fluxo de manutenção ou verificação de agendamento.
- Interface web com histórico da sessão, atalhos interativos, animações e reinício da conversa.
- Interfaces alternativas no terminal e em Streamlit.

## Arquitetura

```mermaid
flowchart LR
    U["Mensagem"] --> H["HawiBot"]
    H --> R{"Regras e estado"}
    R -->|Caso previsto| S["Resposta"]
    R -->|Classificar texto| T["TF-IDF"]
    T --> L["Regressão logística"]
    L --> C{"Limiar de 40%"}
    C -->|Atingido| S
    C -->|Insuficiente| A["Solicitar esclarecimento"]
```

A técnica TF-IDF representa as mensagens numericamente. O classificador aprende associações entre essas representações e rótulos de intenção disponíveis no dataset sintético. O HawiBot utiliza o resultado do classificador, combinado com regras e estado contextual, para selecionar uma resposta.

O modelo é treinado localmente ao iniciar a aplicação, sem utilizar APIs de IA generativa.

## Avaliação preliminar

Resultado reportado pelo script `avaliar.py`, com 18 mensagens fictícias de avaliação e nove categorias:

| Métrica | Resultado | Interpretação |
| --- | ---: | --- |
| Acurácia geral | 94,4% | 17 de 18 classificações corretas |
| Cobertura | 72,2% | 13 de 18 classificações passaram pelo limiar |
| Acurácia das classificações aceitas | 100,0% | 13 de 13 classificações aceitas corretas |

Os resultados representam apenas esse pequeno conjunto de exemplos, utilizado durante o desenvolvimento. Não são uma garantia de desempenho com mensagens reais. O limiar de 40% é experimental, e as estimativas de probabilidade não foram validadas como probabilidades calibradas.

## Tecnologias

- Python 3.14
- Scikit-learn 1.10.0
- TF-IDF e regressão logística
- Streamlit 1.68.0 (interface alternativa)
- HTML, CSS, JavaScript e servidor HTTP local em Python

## Estrutura do projeto

```text
Chatbot-IA/
├── dataset.csv
├── modelo.py
├── avaliar.py
├── hawibot.py
├── hawibot_web.py
├── app.py
├── .streamlit/
│   └── config.toml
├── requirements.txt
├── .gitignore
└── README.md
```

- `dataset.csv`: mensagens fictícias e seus respectivos rótulos.
- `modelo.py`: vetoriza o texto, treina e permite testar o modelo.
- `avaliar.py`: avalia o classificador com exemplos separados do treinamento.
- `hawibot.py`: regras, respostas, classificação e estado da conversa.
- `hawibot_web.py`: interface web principal e servidor HTTP local.
- `app.py`: interface alternativa implementada em Streamlit.

## Como executar

### Windows (PowerShell)

Com o Python 3.14 instalado, abra o terminal na pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe hawibot_web.py
```

### Linux ou macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python hawibot_web.py
```

Acesse a aplicação em **http://localhost:8502**. Para encerrá-la, pressione Ctrl+C no terminal.

### Interfaces e testes alternativos

Com o ambiente virtual ativado:

```bash
python hawibot.py
python modelo.py
python avaliar.py
python -m streamlit run app.py
```

## Limitações e próximos passos

- O dataset é sintético e pequeno; é necessário ampliar e validar os exemplos.
- A memória é limitada a um fluxo contextual específico.
- O modelo não é um LLM e não gera respostas livres.
- A interface principal utiliza um servidor HTTP local de demonstração, não preparado para produção pública.
- Possíveis evoluções: avaliação mais ampla, melhoria de detecção de mensagens ambíguas, testes automatizados adicionais e integração com sistemas de demonstração.

## Autoria

**Hawilla da Silva Vieira** — projeto de aprendizado prático em Engenharia de IA, desenvolvido durante os estudos de Inteligência Artificial e Aprendizado de Máquina, com apoio de IA na elaboração, revisão e evolução do código.
