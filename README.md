# Smart Office

Projeto em **Python** que simula o monitoramento de um ambiente de escritório. A aplicação gera dados fictícios de temperatura, luminosidade e ocupação, armazena as medições em CSV e permite explorá-las em um dashboard interativo.

> **Importante:** os valores são simulados por código. O projeto não está conectado a sensores físicos e os resultados não representam medições reais de um escritório.

## Funcionalidades

- Simulação de leituras de temperatura.
- Simulação de luminosidade.
- Simulação do estado de ocupação.
- Geração e armazenamento de medições em arquivo CSV.
- Leitura e validação dos dados para uso no dashboard.
- Filtro do histórico por intervalo de datas.
- Indicadores de médias para os sensores.
- Gráficos temporais de temperatura, luminosidade e ocupação.
- Exibição opcional da tabela de medições.
- Exportação dos dados filtrados para CSV.
- Estilização da interface por meio de arquivo CSS.

## Tecnologias

| Tecnologia | Utilização |
| --- | --- |
| Python | Simulação e lógica da aplicação |
| NumPy | Geração de valores numéricos simulados |
| Pandas | Leitura, organização e análise dos dados |
| Streamlit | Dashboard interativo |
| Matplotlib | Recursos de visualização usados nos scripts do projeto |
| CSV | Armazenamento tabular das medições |
| CSS | Personalização visual do dashboard |

## Estrutura do projeto

```text
smart-office/
├── data/                 # Dados gerados pela simulação
├── src/                  # Scripts de simulação e geração de gráficos
├── tests/                # Testes automatizados
├── graficos/             # Gráficos e indicadores gerados
├── app.py                # Aplicação Streamlit
├── style.css             # Estilos do dashboard
├── requirements.txt      # Dependências Python
└── README.md
```

## Requisitos

- Python instalado.
- pip disponível pelo interpretador Python.
- Dependências listadas em `requirements.txt`.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/IgorOliveira334/smart-office.git
cd smart-office
```

Instale as dependências:

**Windows**
```powershell
py -m pip install -r requirements.txt
```

**Linux ou macOS**
```bash
python3 -m pip install -r requirements.txt
```

## Executar o dashboard

Na pasta raiz do projeto:

```bash
py -m streamlit run app.py
```

Em Linux ou macOS, se necessário, utilize `python3 -m streamlit run app.py`.

O Streamlit inicia um servidor local e informa o endereço para abrir o dashboard no navegador.

## Executar os scripts

Os scripts de simulação e geração de gráficos ficam na pasta `src/`. Execute-os a partir da raiz do repositório, por exemplo:

```powershell
py .\src\simulador_smart_office.py
py .\src\gerar_graficos.py
```

O simulador atualiza o arquivo `data/smart_office_data.csv`, que é utilizado pelo dashboard e pelo gerador de gráficos.

## Testes

Execute os testes automatizados a partir da raiz do repositório:

```bash
py -m unittest discover -s tests -v
```

Em Linux ou macOS, utilize `python3 -m unittest discover -s tests -v`.

## Sensores simulados

| Identificador | Dado representado |
| --- | --- |
| `sensor_temp` | Temperatura do ambiente |
| `sensor_lux` | Luminosidade |
| `sensor_ocupacao` | Estado/nível de ocupação |

## Objetivo de aprendizagem

O projeto permite praticar Python, geração de dados, manipulação de CSV, análise exploratória, visualização de informações e construção de dashboards.

## Próximos passos possíveis

- Integrar sensores físicos ou uma fonte real de telemetria.
- Implementar atualização periódica das leituras.
- Criar alertas baseados em limites configuráveis.
- Ampliar os indicadores e os filtros do dashboard.

## Autor

**Igor Oliveira** · [GitHub](https://github.com/IgorOliveira334)
