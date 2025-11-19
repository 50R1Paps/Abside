# Design Pattern Knowledge Base Pipeline

Pipeline standalone per processare documenti e generare automaticamente schede di design pattern standardizzate per la knowledge base di Abside.

## 🎯 Funzionalità

- **Estrazione multi-formato**: Supporta PDF, Markdown, DOCX, TXT
- **Analisi LLM**: Estrae informazioni strutturate usando LLM (OpenAI, Anthropic, o manuale)
- **Generazione automatica**: Crea schede markdown standardizzate
- **Validazione**: Verifica che i dati siano completi e corretti
- **Integrazione**: I file generati sono automaticamente disponibili nell'MCP server

## 📦 Installazione

### Dipendenze Base (Obbligatorie)

```bash
# Già installate con Abside
pip install fastmcp
```

### Dipendenze Opzionali

```bash
# Per supporto PDF
pip install pypdf2

# Per supporto DOCX
pip install python-docx

# Per LLM OpenAI
pip install openai

# Per LLM Anthropic
pip install anthropic
```

## 🚀 Utilizzo

### Modalità Manuale (Default)

La modalità manuale ti permette di usare qualsiasi interfaccia LLM (Claude Desktop, ChatGPT web, etc.):

```bash
python -m pipeline.main docs/adapter-pattern.md
```

La pipeline:
1. Estrae il testo dal documento
2. Mostra un prompt da copiare nel tuo LLM
3. Ti chiede di incollare la risposta JSON
4. Genera la scheda markdown

### Modalità OpenAI

```bash
python -m pipeline.main docs/adapter-pattern.pdf --llm openai --api-key sk-...
```

### Modalità Anthropic

```bash
python -m pipeline.main docs/adapter-pattern.md --llm anthropic --api-key sk-ant-...
```

### Opzioni Avanzate

```bash
# Output in directory personalizzata
python -m pipeline.main docs/pattern.md --output-dir ./my-patterns

# Nome file personalizzato
python -m pipeline.main docs/pattern.md --output-filename custom-name.md

# Sovrascrivere file esistenti
python -m pipeline.main docs/pattern.md --overwrite

# Listare pattern esistenti
python -m pipeline.main --list-patterns
```

## 📋 Formato Input

Il documento può contenere informazioni su un design pattern in qualsiasi formato. La pipeline è abbastanza intelligente da estrarre:

- Nome del pattern e sinonimi
- Descrizione breve e dettagliata
- Contesto storico e autori
- Pattern correlati
- Use cases, pros, cons
- Esempi di codice

### Esempio di Documento Input (Markdown)

```markdown
# Adapter Pattern

The Adapter pattern allows incompatible interfaces to work together.
It acts as a bridge between two incompatible interfaces.

## When to Use
- When you want to use an existing class with an incompatible interface
- When you need to create a reusable class that cooperates with unrelated classes

## Advantages
- Increases reusability of existing code
- Provides flexibility in system design

## Example in Java
[code example...]
```

## 📤 Formato Output

La pipeline genera file markdown standardizzati con questa struttura:

```markdown
### **Name**
Pattern Name

### **Synonyms**
Alternative names

### **Short Description**
Brief description

### **Author and Historical Notes**
Historical context

### **Related Design Patterns**
* Related Pattern 1
* Related Pattern 2

### **Use Cases and When to Use It**
* Use case 1
* Use case 2

### **Pros**
* Advantage 1

### **Cons**
* Disadvantage 1

### **Low-Level Detailed Description**
Technical details

### **Usage Example**

#### **Java Example**
```java
// code
```

#### **Python Example**
```python
# code
```
```

## 🔄 Workflow Completo

```
1. Prepara documento (PDF/MD/DOCX/TXT)
   ↓
2. Esegui pipeline
   python -m pipeline.main path/to/document.pdf
   ↓
3. [Se modalità manuale] Copia prompt → Incolla in LLM → Copia risposta
   ↓
4. Pipeline genera scheda markdown
   ↓
5. File salvato in src/servers/design_patterns_mcp/resources/
   ↓
6. Riavvia MCP server per caricare nuovo pattern
```

## 🛠️ Architettura Pipeline

```
pipeline/
├── __init__.py
├── main.py                  # Entry point e orchestrazione
├── document_processor.py    # Estrazione testo da documenti
├── llm_extractor.py        # Analisi LLM e estrazione strutturata
├── pattern_generator.py    # Generazione markdown standardizzato
└── README.md               # Questa documentazione
```

### Componenti

#### **DocumentProcessor**
- Gestisce estrazione da PDF, DOCX, Markdown, TXT
- Auto-detection del formato
- Gestione errori robusta

#### **LLMPatternExtractor**
- Supporto multi-provider (OpenAI, Anthropic, Manual)
- Prompt engineering ottimizzato
- Output JSON strutturato

#### **PatternCardGenerator**
- Template standardizzato
- Validazione dati
- Formattazione markdown consistente

## 📝 Esempi Pratici

### Esempio 1: Processare un PDF

```bash
# Installa dipendenza PDF se necessario
pip install pypdf2

# Processa il documento
python -m pipeline.main documents/strategy-pattern.pdf
```

### Esempio 2: Batch Processing

```bash
# Script bash per processare multipli documenti
for file in documents/*.md; do
    python -m pipeline.main "$file"
done
```

### Esempio 3: Con API OpenAI

```bash
# Imposta API key come variabile d'ambiente
export OPENAI_API_KEY="sk-..."

# Processa con OpenAI
python -m pipeline.main docs/observer.md --llm openai --api-key $OPENAI_API_KEY
```

## 🔍 Troubleshooting

### Errore: "PDF extraction requires additional dependencies"

```bash
pip install pypdf2
```

### Errore: "DOCX extraction requires additional dependencies"

```bash
pip install python-docx
```

### Errore: "File already exists"

Usa `--overwrite` per sovrascrivere:
```bash
python -m pipeline.main docs/pattern.md --overwrite
```

### JSON non valido in modalità manuale

Assicurati di copiare **solo** il JSON dalla risposta dell'LLM, senza markdown code blocks o testo aggiuntivo.

## 🎨 Personalizzazione

### Modificare il Template

Edita `pattern_generator.py` per cambiare la struttura delle schede:

```python
def _build_markdown(self, data: Dict[str, Any]) -> str:
    # Aggiungi o modifica sezioni qui
    sections.append(f"### **Custom Section**\n\n{data['custom_field']}\n")
```

### Modificare il Prompt LLM

Edita `llm_extractor.py` per personalizzare l'estrazione:

```python
EXTRACTION_PROMPT = """
Your custom prompt here...
"""
```

### Cambiare Directory Output Default

Edita `pattern_generator.py`:

```python
def __init__(self, output_dir: str = None):
    if output_dir:
        self.output_dir = Path(output_dir)
    else:
        self.output_dir = Path("./my-custom-path")
```

## 🤝 Integrazione con MCP Server

I file generati sono automaticamente compatibili con il server MCP. Dopo aver generato nuove schede:

1. I file sono salvati in `src/servers/design_patterns_mcp/resources/`
2. Riavvia il server MCP
3. Le nuove risorse sono disponibili via `design-patterns://pattern-name`

## 📊 Metriche e Validazione

La pipeline valida automaticamente:
- ✓ Nome pattern presente
- ✓ Descrizione breve presente
- ✓ JSON ben formato
- ✓ File non duplicato (a meno di --overwrite)

## 🔐 Best Practices

1. **Backup**: Fai backup della directory resources prima di batch processing
2. **Review**: Rivedi sempre le schede generate prima di committare
3. **Naming**: Usa nomi file consistenti (lowercase, hyphen-separated)
4. **Testing**: Testa con un documento semplice prima di processare batch
5. **API Keys**: Non committare API keys, usa variabili d'ambiente

## 📚 Risorse Aggiuntive

- [Model Context Protocol](https://modelcontextprotocol.io)
- [FastMCP Documentation](https://github.com/jlowin/fastmcp)
- [Design Patterns (GoF)](https://en.wikipedia.org/wiki/Design_Patterns)
