# Smart Office

Projeto em **Python** que simula o monitoramento de um ambiente de escritório. A aplicação gera dados fictícios de temperatura, luminosidade e ocupação, armazena as medições em CSV e permite explorá-las em um dashboard interativo.

> **Importante:** os valores são simulados por código. O projeto não está conectado a sensores físicos e os resultados não representam medições reais.

## Funcionalidades

- Simulação de leituras de temperatura, luminosidade e ocupação.
- Geração e armazenamento de medições em CSV.
- Validação de parâmetros, dados, faixas dos sensores e medições duplicadas.
- Dashboard interativo com filtros por intervalo de datas.
- Indicadores de médias, temperaturas mínima e máxima, ocupação e volume de medições.
- Gráficos temporais de temperatura, luminosidade e ocupação.
- Alertas configuráveis para temperatura e luminosidade.
- Análise diária com temperatura média/máxima, luminosidade diurna média e ocupação percentual.
- Gráficos de tendência diária e comparativo de ocupação.
- Exportação das medições filtradas e do resumo diário para CSV.
- Atualização manual dos dados no dashboard e cache com validade de 60 segundos.
- Geração de gráficos PNG, indicadores gerais e resumo diário em CSV.
- Testes automatizados e integração contínua com GitHub Actions.

## Tecnologias

| Tecnologia | Utilização |
| --- | --- |
| Python | Simulação e lógica da aplicação |
| NumPy | Geração de valores numéricos simulados |
| Pandas | Leitura, organização e análise dos dados |
| Streamlit | Dashboard interativo |
| Matplotlib | Geração de gráficos PNG |
| CSV | Armazenamento tabular das medições |
| CSS | Personalização visual do dashboard |

## Estrutura do projeto

```text
smart-office/
├── .github/
│   └── workflows/
│       └── python-ci.yml
├── data/
│   └── smart_office_data.csv
├── graficos/                 # Arquivos gerados pelo relatório
├── src/
│   ├── analise.py
│   ├── gerar_graficos.py
│   └── simulador_smart_office.py
├── tests/
│   └── test_simulador.py
├── app.py
├── requirements.txt
├── style.css
├── .gitignore
└── README.md
```

## Requisitos

- Python 3.10 ou superior.
- pip disponível pelo interpretador Python.
- Dependências listadas em `requirements.txt`.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/IgorOliveira334/smart-office.git
cd smart-office
```

(Opcional, recomendado) crie e ative um ambiente virtual.

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

## Executar o projeto

### 1. Gerar os dados simulados

Execute a partir da pasta raiz:

```powershell
py .\src\simulador_smart_office.py
```

Em Linux ou macOS:

```bash
python3 src/simulador_smart_office.py
```

O simulador cria, se necessário, a pasta `data/` e grava as medições em `data/smart_office_data.csv`. A execução padrão gera sete dias de dados, com uma leitura a cada 15 minutos para cada sensor.

### 2. Abrir o dashboard

Na pasta raiz do projeto:

```powershell
py -m streamlit run app.py
```

Em Linux ou macOS:

```bash
python3 -m streamlit run app.py
```

O Streamlit inicia um servidor local e informa o endereço para abrir o dashboard no navegador. Na barra lateral, é possível selecionar o período, configurar limites de alerta e atualizar os dados manualmente.

### 3. Gerar gráficos e indicadores em arquivos

```powershell
py .\src\gerar_graficos.py
```

Em Linux ou macOS:

```bash
python3 src/gerar_graficos.py
```

Os arquivos são salvos na pasta `graficos/`:

- `temperatura.png`, `luminosidade.png` e `ocupacao.png`: séries temporais dos sensores.
- `temperatura_diaria.png` e `ocupacao_diaria.png`: tendências por dia.
- `indicadores.csv`: indicadores gerais do período.
- `resumo_diario.csv`: indicadores agrupados por data.

## Testes

Execute os testes automatizados a partir da raiz do repositório:

```powershell
py -m unittest discover -s tests -v
```

Em Linux ou macOS:

```bash
python3 -m unittest discover -s tests -v
```

A integração contínua também executa os testes e verifica a sintaxe dos arquivos Python a cada push e pull request.

## Sensores simulados

| Identificador | Dado representado |
| --- | --- |
| `sensor_temp` | Temperatura do ambiente, em °C |
| `sensor_lux` | Luminosidade, em lux |
| `sensor_ocupacao` | Estado de ocupação: 0 (vazio) ou 1 (ocupado) |

## Objetivo de aprendizagem

O projeto permite praticar Python, geração de dados, manipulação de CSV, análise exploratória, visualização de informações, testes automatizados e construção de dashboards.

## Próximos passos

- Integrar sensores físicos ou uma fonte real de telemetria.
- Implementar atualização automática periódica das leituras.
- Ampliar os alertas com notificações e histórico de ocorrências.
- Adicionar novos sensores e indicadores de eficiência energética.

## Autor

**Igor Oliveira** · [GitHub](https://github.com/IgorOliveira334)
