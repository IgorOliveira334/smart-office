# Smart Office — Simulador de Dados

Projeto em Python que simula a coleta de dados de sensores de um ambiente de escritório inteligente e exporta os registros gerados para um arquivo CSV.

O simulador gera dados fictícios de temperatura, luminosidade e ocupação. O objetivo é praticar geração, organização e exportação de dados que poderiam ser utilizados em protótipos de soluções para ambientes inteligentes.

## Funcionalidades

- Geração de registros em intervalos de 15 minutos ao longo de sete dias.
- Simulação de medições de temperatura.
- Simulação de níveis de luminosidade, considerando períodos diurnos e noturnos.
- Simulação do estado de ocupação do ambiente.
- Organização dos registros em uma tabela com data e hora, identificador do sensor e valor medido.
- Exportação dos dados para `smart_office_data.csv`.

## Tecnologias e bibliotecas

| Tecnologia | Utilização |
| --- | --- |
| Python 3 | Linguagem utilizada no simulador |
| Pandas | Organização dos dados em DataFrame e exportação CSV |
| NumPy | Geração de valores para as medições |
| CSV | Formato de saída dos dados |

## Estrutura do projeto

- `simulador_smart_office.py` — script responsável pela simulação.
- `smart_office_data.csv` — conjunto de dados gerado.
- `README.md` — documentação do projeto.

## Requisitos

- Python 3.
- pip.

## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/IgorOliveira334/smart-office.git
   ```

2. Entre na pasta:

   ```bash
   cd smart-office
   ```

3. Instale as dependências:

   ```bash
   pip install pandas numpy
   ```

4. Execute o simulador:

   ```bash
   python simulador_smart_office.py
   ```

5. O arquivo `smart_office_data.csv` será gerado ou sobrescrito na pasta atual.

## Formato dos dados

O CSV utiliza três colunas:

| Coluna | Descrição |
| --- | --- |
| `timestamp` | Data e hora da medição |
| `sensor_id` | Identificador do sensor |
| `valor` | Valor registrado pelo sensor |

Identificadores utilizados:

- `sensor_temp` — temperatura em graus Celsius.
- `sensor_lux` — luminosidade em lux.
- `sensor_ocupacao` — ocupação, representada por 0 (livre) ou 1 (ocupado).

## Observações

Os valores são simulados por meio de distribuições e probabilidades definidas no script. Por isso, uma nova execução pode produzir resultados diferentes. As medições não representam leituras de sensores físicos.

## Possíveis evoluções

- Criar gráficos para visualizar temperatura, luminosidade e ocupação.
- Permitir configurar o período e a frequência de coleta.
- Adicionar análises estatísticas sobre os dados.
- Integrar o simulador a um painel de monitoramento.

## Autor

**Igor Oliveira**

- [GitHub](https://github.com/IgorOliveira334)
- [LinkedIn](https://www.linkedin.com/in/igor-oliveira-15b949320/)
- [E-mail](mailto:igor.oliveira.7780@gmail.com)
