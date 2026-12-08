# Smart Office — Simulador de Dados

Projeto em Python que simula a coleta de dados de sensores de um ambiente de escritório inteligente e exporta os registros gerados para um arquivo CSV.

O script cria uma série temporal com medições simuladas de temperatura, luminosidade e ocupação, permitindo explorar dados que poderiam ser utilizados em estudos e protótipos de soluções para ambientes inteligentes.

## O que o projeto faz

- Gera registros em intervalos de 15 minutos ao longo de sete dias.
- Simula medições de temperatura.
- Simula níveis de luminosidade, considerando períodos diurnos e noturnos.
- Simula o estado de ocupação do ambiente.
- Organiza os registros em uma tabela com data e hora, identificador do sensor e valor medido.
- Exporta os dados para smart_office_data.csv.

## Tecnologias e bibliotecas

| Tecnologia | Utilização |
| --- | --- |
| Python | Linguagem do simulador |
| Pandas | Organização dos dados em DataFrame e exportação CSV |
| NumPy | Geração de valores aleatórios para as medições |
| CSV | Formato de saída dos dados |

## Estrutura do projeto

- simulador_smart_office.py — script responsável pela simulação.
- smart_office_data.csv — conjunto de dados gerado.
- README.md — documentação do projeto.

## Requisitos

- Python 3.
- pip.

## Como executar

1. Clone o repositório: https://github.com/IgorOliveira334/smart-office
2. Entre na pasta smart-office.
3. Instale as dependências:

       pip install pandas numpy

4. Execute o simulador:

       python simulador_smart_office.py

5. O arquivo smart_office_data.csv será gerado ou sobrescrito na pasta atual.

## Formato dos dados

O CSV possui três colunas:

| Coluna | Descrição |
| --- | --- |
| timestamp | Data e hora da medição |
| sensor_id | Identificador do sensor simulado |
| valor | Valor registrado pelo sensor |

Os identificadores utilizados são:

- sensor_temp: temperatura em graus Celsius.
- sensor_lux: luminosidade em lux.
- sensor_ocupacao: ocupação, representada por 0 (livre) ou 1 (ocupado).

## Observações

Os valores são gerados aleatoriamente com distribuições e probabilidades definidas no script. Por isso, uma nova execução pode produzir um conjunto de dados diferente. As medições são simuladas e não representam leituras de sensores físicos.

## Possíveis evoluções

- Criar gráficos para visualizar temperatura, luminosidade e ocupação.
- Permitir configurar o período e a frequência de coleta.
- Adicionar análises e estatísticas sobre os dados gerados.
- Integrar o simulador a um painel de monitoramento.

## Autor

**Igor Oliveira**

- GitHub: [IgorOliveira334](https://github.com/IgorOliveira334)
- LinkedIn: [Perfil profissional](https://www.linkedin.com/in/igor-oliveira-15b949320/)
