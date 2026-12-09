# Smart Office

Projeto desenvolvido em Python para simular dados de sensores de um escritório inteligente (Smart Office).

O simulador gera medições de temperatura, luminosidade e ocupação, organiza os dados com Pandas e exporta os resultados para um arquivo CSV.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
| --- | --- |
| Python 3 | Linguagem utilizada no simulador |
| Pandas | Organização dos dados em DataFrame e exportação CSV |
| NumPy | Geração de valores para as medições |
| CSV | Formato de armazenamento dos dados |

## Estrutura do projeto

```text
smart-office/
├── data/
│   └── smart_office_data.csv
├── src/
│   └── simulador_smart_office.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Requisitos

- Python 3 instalado.
- pip disponível pelo Python.

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/IgorOliveira334/smart-office.git
```

2. Entre na pasta do projeto:

```bash
cd smart-office
```

3. Instale as dependências:

```bash
py -m pip install -r requirements.txt
```

4. Execute o simulador:

```bash
py src/simulador_smart_office.py
```

5. Após a execução, os dados serão gerados ou sobrescritos em:

```text
data/smart_office_data.csv
```

## Formato dos dados

O arquivo CSV utiliza três colunas:

| Coluna | Descrição |
| --- | --- |
| `timestamp` | Data e hora da medição |
| `sensor_id` | Identificador do sensor |
| `valor` | Valor registrado pelo sensor |

### Sensores simulados

- `sensor_temp` — temperatura em graus Celsius.
- `sensor_lux` — luminosidade em lux.
- `sensor_ocupacao` — ocupação, representada por 0 (livre) ou 1 (ocupado).

## Funcionamento

O simulador gera medições a cada 15 minutos durante sete dias.

Os valores são simulados por meio de distribuições estatísticas e probabilidades definidas no código. Por isso, uma nova execução pode produzir resultados diferentes.

As medições são fictícias e não representam leituras de sensores físicos.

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