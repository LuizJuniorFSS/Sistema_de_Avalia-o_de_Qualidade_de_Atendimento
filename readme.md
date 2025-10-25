# 🤖 Sistema de Avaliação da Qualidade do Atendimento - Lógica Fuzzy

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![NumPy](https://img.shields.io/badge/NumPy-1.21+-orange.svg)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.5+-green.svg)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Um sistema inteligente de avaliação da qualidade do atendimento ao cliente utilizando **Lógica Fuzzy**. O sistema analisa dois parâmetros principais - **tempo de espera** e **cordialidade do atendente** - para determinar a qualidade geral do atendimento.

## 📋 Índice

- [Características](#-características)
- [Como Funciona](#-como-funciona)
- [Instalação](#-instalação)
- [Uso](#-uso)
- [Exemplos](#-exemplos)
- [Visualizações](#-visualizações)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Contribuição](#-contribuição)
- [Licença](#-licença)

## ✨ Características

- **Sistema Fuzzy Completo**: Implementação de lógica fuzzy com 5 regras de inferência
- **Funções de Pertinência**: Triangulares e trapezoidais para modelagem precisa
- **Defuzzificação**: Método de média ponderada para resultado final
- **Visualizações Interativas**: Gráficos das funções de pertinência e superfície de qualidade
- **Casos de Teste**: Exemplos predefinidos para validação do sistema
- **Interface Amigável**: Saída formatada com emojis e classificações textuais

## 🧠 Como Funciona

### Variáveis de Entrada

1. **Tempo de Espera** (0-60 minutos)
   - **Rápido**: 0-20 min (função trapezoidal)
   - **Médio**: 10-30 min (função triangular)
   - **Lento**: 20-60 min (função trapezoidal)

2. **Cordialidade** (0-10 pontos)
   - **Baixa**: 0-4 pontos (função trapezoidal)
   - **Média**: 2-8 pontos (função triangular)
   - **Alta**: 6-10 pontos (função trapezoidal)

### Regras de Inferência

1. **SE** tempo é rápido **E** cordialidade é alta **→** Qualidade **EXCELENTE**
2. **SE** tempo é rápido **E** cordialidade é média **→** Qualidade **BOA**
3. **SE** tempo é médio **E** cordialidade é alta **→** Qualidade **BOA**
4. **SE** tempo é médio **E** cordialidade é média **→** Qualidade **REGULAR**
5. **CASO CONTRÁRIO** **→** Qualidade **RUIM**

### Saída

- **Qualidade Final**: Valor numérico de 0-10
- **Classificação**: EXCELENTE 🌟 | BOM 👍 | REGULAR 😐 | RUIM 👎

## 🚀 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/sistema-fuzzy-atendimento.git
cd sistema-fuzzy-atendimento
```

2. **Instale as dependências**
```bash
pip install -r requirements.txt
```

### Dependências

```
numpy>=1.21.0
matplotlib>=3.5.0
```

## 💻 Uso

### Execução Básica

```bash
python sistema_fuzzy_atendimento.py
```

### Uso Programático

```python
from sistema_fuzzy_atendimento import SistemaFuzzyAtendimento

# Criar instância do sistema
sistema = SistemaFuzzyAtendimento()

# Avaliar um atendimento
resultado = sistema.avaliar_atendimento(tempo=15, cordialidade=8)

print(f"Qualidade: {resultado['qualidade_final']:.2f}/10")
print(f"Graus de pertinência:")
print(f"  Excelente: {resultado['excelente']:.3f}")
print(f"  Boa: {resultado['boa']:.3f}")
print(f"  Regular: {resultado['regular']:.3f}")
print(f"  Ruim: {resultado['ruim']:.3f}")
```

## 📊 Exemplos

### Caso 1: Atendimento Excelente
```python
resultado = sistema.avaliar_atendimento(tempo=8, cordialidade=9)
# Saída: Qualidade: 8.85/10 - EXCELENTE 🌟
```

### Caso 2: Atendimento Regular
```python
resultado = sistema.avaliar_atendimento(tempo=25, cordialidade=5)
# Saída: Qualidade: 5.00/10 - REGULAR 😐
```

### Caso 3: Atendimento Ruim
```python
resultado = sistema.avaliar_atendimento(tempo=45, cordialidade=2)
# Saída: Qualidade: 2.00/10 - RUIM 👎
```

## 📈 Visualizações

O sistema gera automaticamente três visualizações:

1. **Funções de Pertinência - Tempo**: Mostra como o tempo é classificado
2. **Funções de Pertinência - Cordialidade**: Mostra como a cordialidade é avaliada
3. **Superfície de Qualidade**: Mapa de calor 3D da qualidade em função dos parâmetros

![Visualizações do Sistema](sistema_fuzzy_visualizacao.png)

### Gerando Visualizações

```python
sistema = SistemaFuzzyAtendimento()
sistema.plotar_funcoes_pertinencia()
# Salva automaticamente como 'sistema_fuzzy_visualizacao.png'
```

## 📁 Estrutura do Projeto

```
sistema-fuzzy-atendimento/
│
├── sistema_fuzzy_atendimento.py    # Código principal do sistema
├── requirements.txt                # Dependências do projeto
├── readme.md                       # Este arquivo
├── sistema_fuzzy_visualizacao.png  # Visualizações geradas
└── LICENSE                         # Licença do projeto
```

## 🔧 Funcionalidades Técnicas

### Classe Principal: `SistemaFuzzyAtendimento`

#### Métodos Principais:

- `avaliar_atendimento(tempo, cordialidade)`: Avalia a qualidade do atendimento
- `testar_sistema()`: Executa casos de teste predefinidos
- `plotar_funcoes_pertinencia()`: Gera visualizações do sistema

#### Funções de Pertinência:

- `tempo_rapido(x)`, `tempo_medio(x)`, `tempo_lento(x)`
- `cordialidade_baixa(x)`, `cordialidade_media(x)`, `cordialidade_alta(x)`

### Algoritmo de Defuzzificação

O sistema utiliza o método de **média ponderada** para converter os graus de pertinência em um valor numérico final:

```
Qualidade = (Σ(grau_i × peso_i)) / Σ(grau_i)
```

Onde os pesos são:
- Excelente: 9.0
- Boa: 7.0
- Regular: 5.0
- Ruim: 2.0

## 🎯 Casos de Teste Incluídos

O sistema inclui 4 casos de teste predefinidos:

| Caso | Tempo (min) | Cordialidade | Descrição | Resultado Esperado |
|------|-------------|--------------|-----------|-------------------|
| 1 | 8 | 9 | Atendimento rápido e muito cordial | EXCELENTE 🌟 |
| 2 | 15 | 6 | Atendimento médio | BOM 👍 |
| 3 | 35 | 3 | Atendimento demorado e pouco cordial | RUIM 👎 |
| 4 | 12 | 8 | Bom atendimento geral | BOM 👍 |

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Ideias para Melhorias

- Adicionar mais variáveis de entrada (resolução do problema, satisfação pós-atendimento)
- Implementar interface web interativa
- Adicionar persistência de dados
- Criar API REST para integração
- Implementar aprendizado de máquina para ajuste automático das regras

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

Desenvolvido como parte do projeto **U2_A3_SOLUÇÕES_EM_INTELIGÊNCIA_ARTIFICIAL**.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!
