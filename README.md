# Price App

# 📆 Plano de Desenvolvimento — 1 mês

---

## 🔹 SEMANA 1 — Fundamentos e modelo de preço

### 🎯 Objetivo

Ter o **coração do sistema** definido e testável, mesmo sem interface final.

---

### 📌 Tarefas

* [ ] Definir formalmente as 5 variáveis:

  * Custo Fixo
  * Custo Variável
  * Impostos (%)
  * Comissão (%)
  * Margem (%)
  * Ficha tecnica do produto.
* [ ] Definir regras de validação:
-> Funções a serem implementada.
  * soma de percentuais < 100%
  * custos ≥ 0
* [ ] Criar o **modelo matemático final**
* [ ] Criar funções puras de cálculo
* [ ] Escrever testes simples (manual ou `unittest`)

---

### 📦 Entregáveis

* `pricing_model.py`
* `calculator.py`
* Script CLI simples para teste do cálculo

---

### ✅ Critério de sucesso

* Você consegue calcular preço para:

  * produto
  * serviço
  * cenário com imposto alto
  * cenário inviável

---

## 🔹 SEMANA 2 — Estrutura do app e primeira interface

### 🎯 Objetivo

Ter o **aplicativo abrindo no Windows**, com interface funcional.

---

### 📌 Tarefas

* [ ] Criar estrutura de pastas do projeto
* [ ] Configurar PySide6
* [ ] Criar janela principal
* [ ] Criar formulário com as 5 variáveis
* [ ] Botão “Calcular”
* [ ] Exibir preço final em tela

---

### 📦 Entregáveis

* `main_window.py`
* App abre e calcula preço

---

### ✅ Critério de sucesso

* Usuário comum consegue:

  * abrir
  * preencher
  * calcular
  * ver o preço

---

## 🔹 SEMANA 3 — Usabilidade, cenários e feedback

### 🎯 Objetivo

Transformar a calculadora em **ferramenta de consultoria**.

---

### 📌 Tarefas

* [ ] Separar custos × percentuais visualmente
* [ ] Mensagens de erro claras
* [ ] Alertas:

  * margem inviável
  * prejuízo
* [ ] Simulação de cenários:

  * alterar margem
  * alterar comissão
* [ ] Exibir resumo do preço:

  * custo
  * impostos
  * lucro

---

### 📦 Entregáveis

* Tela de resultado melhorada
* Sistema de validação visual

---

### ✅ Critério de sucesso

* O app “explica” o preço
* Usuário entende **por que** chegou naquele valor

---

## 🔹 SEMANA 4 — Persistência, acabamento e empacotamento

### 🎯 Objetivo

Ter um **produto mínimo distribuível**.

---

### 📌 Tarefas

* [ ] Salvar cálculos (JSON ou SQLite)
* [ ] Listar cálculos anteriores
* [ ] Exportar resultado (CSV ou PDF simples)
* [ ] Ajustes visuais finais
* [ ] Empacotar em `.exe` (PyInstaller)
* [ ] Testar em outro computador Windows

---

### 📦 Entregáveis

* Executável Windows
* App funcional offline

---

### ✅ Critério de sucesso

* Você entrega o app para alguém usar sem Python
* Funciona sem erro crítico

---

## 🧠 Organização semanal (realista)

Sugestão:

* **4 dias por semana**
* **2–3 horas por dia**
* Total: ~40–45h no mês

---

## 🧭 Ao final do mês você terá

✔ Um app desktop funcional
✔ Lógica de preço sólida
✔ Base para consultoria
✔ Base para evolução (gráficos, multiusuário, SaaS)