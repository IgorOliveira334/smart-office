# 🏢 Smart Office

Sistema de monitoramento inteligente de ambientes corporativos, desenvolvido em Python, com simulação de sensores, análise de dados e dashboard interativo.

## 📌 Sobre o projeto

O Smart Office é um projeto educacional que simula o monitoramento de um escritório por meio de sensores de temperatura, luminosidade e ocupação.

Os dados são processados com Python e Pandas e apresentados em gráficos e indicadores através de uma aplicação interativa desenvolvida com Streamlit.

**Importante:** os dados utilizados atualmente são simulados e não representam medições de sensores físicos.

## 🚀 Funcionalidades

- Simulação de sensores de temperatura.
- Simulação de luminosidade.
- Simulação de ocupação do ambiente.
- Armazenamento das medições em CSV.
- Geração automática de gráficos.
- Cálculo de indicadores.
- Dashboard interativo.
- Filtro de dados por período.
- Visualização de histórico de medições.
- Exportação dos dados filtrados em CSV.
- Interface personalizada com CSS.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- HTML/CSS (personalização da interface)

## 📂 Estrutura do projeto

```text
smart-office/
├── data/
│   └── smart_office_data.csv
├── src/
│   ├── gerar_graficos.py
│   └── simulador_smart_office.py
├── graficos/
│   ├── indicadores.csv
│   ├── luminosidade.png
│   ├── ocupacao.png
│   └── temperatura.png
├── app.py
├── style.css
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Instalação

É necessário ter Python instalado.

Clone o repositório:

```bash
git clone https://github.com/IgorOliveira334/smart-office.git
```

Entre na pasta do projeto:

```bash
cd smart-office
```

Instale as dependências:

```bash
py -m pip install -r requirements.txt
```

## ▶️ Como executar

Para iniciar a aplicação:

```bash
py -m streamlit run app.py
```

O Streamlit disponibilizará o dashboard no navegador.

Para executar a simulação:

```bash
py .\src\simulador_smart_office.py
```

Para gerar os gráficos e indicadores:

```bash
py .\src\gerar_graficos.py
```

## 🧪 Testes automatizados\n\nExecute os testes da simulação com:\n\n```bash\npy -m unittest discover -s tests -v\n```\n\nA integração contínua também executa os testes e verifica a sintaxe dos arquivos Python a cada push e pull request.\n\n## 📊 Sensores simulados

| Sensor | Descrição |
|---|---|
| sensor_temp | Temperatura do ambiente |
| sensor_lux | Luminosidade do ambiente |
| sensor_ocupacao | Ocupação do escritório |

## 🎯 Objetivos de aprendizagem

Este projeto foi desenvolvido para praticar:

- Programação em Python.
- Manipulação e análise de dados.
- Visualização de informações.
- Desenvolvimento de dashboards.
- Organização de projetos.
- Integração de bibliotecas Python.

## 🔮 Melhorias futuras

- Integração com sensores físicos.
- Atualização automática das medições.
- Sistema de alertas.
- Histórico avançado de dados.
- Indicadores adicionais.
- Melhorias na interface e experiência do usuário.

## 👨‍💻 Autor

**Igor Oliveira**

Projeto desenvolvido para fins educacionais e construção de portfólio na área de tecnologia.