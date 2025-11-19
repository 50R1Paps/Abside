# Pipeline Quick Start Guide

Guida rapida per usare la pipeline di generazione schede design pattern.

## 🚀 Setup Rapido

```bash
# 1. Installa dipendenze base (già fatto se hai installato Abside)
cd Abside

# 2. [Opzionale] Installa supporto per PDF e DOCX
pip install pypdf2 python-docx

# 3. [Opzionale] Installa provider LLM
pip install openai  # Per OpenAI
pip install anthropic  # Per Anthropic
```

## 📝 Uso Base (Modalità Manuale - Consigliata)

### Step 1: Prepara il documento

Crea o trova un documento che descrive un design pattern (PDF, Markdown, DOCX, o TXT).

Esempio: `examples/sample-pattern-document.md` (già incluso)

### Step 2: Esegui la pipeline

```bash
python -m pipeline.main examples/sample-pattern-document.md
```

### Step 3: Segui le istruzioni

La pipeline:

1. **Estrae il testo** dal documento
2. **Mostra un prompt** da copiare
3. **Aspetta che tu incolli** la risposta JSON dall'LLM

```text
================================================================================
MANUAL EXTRACTION MODE
================================================================================

Copy the following prompt and paste it into your LLM:

--------------------------------------------------------------------------------
[Qui vedrai il prompt completo da copiare]
--------------------------------------------------------------------------------

Paste the LLM's JSON response below (or type 'skip' to skip):
(End input with Ctrl+D on Unix/Mac or Ctrl+Z on Windows)
```

### Step 4: Usa il tuo LLM preferito

1. Copia il prompt mostrato
2. Incollalo in Claude Desktop, ChatGPT, o qualsiasi altro LLM
3. Copia la risposta JSON
4. Incollala nel terminale
5. Premi `Ctrl+Z` + `Enter` (Windows) o `Ctrl+D` (Unix/Mac)

### Step 5: Verifica il risultato

```text
✓ Pattern card generated: C:\...\Abside\src\servers\design_patterns_mcp\resources\adapter.md

================================================================================
  Pipeline Complete
================================================================================
✓ Pattern successfully added to knowledge base!
ℹ The new pattern will be available after restarting the MCP server.

Total patterns in knowledge base: 5
```

## 🤖 Uso Avanzato (con API)

### Con OpenAI

```bash
# Imposta la tua API key
set OPENAI_API_KEY=sk-...

# Esegui con OpenAI
python -m pipeline.main examples/sample-pattern-document.md --llm openai --api-key %OPENAI_API_KEY%
```

### Con Anthropic

```bash
# Imposta la tua API key
set ANTHROPIC_API_KEY=sk-ant-...

# Esegui con Anthropic
python -m pipeline.main examples/sample-pattern-document.md --llm anthropic --api-key %ANTHROPIC_API_KEY%
```

## 📁 Processare Multipli Documenti

### Batch Processing (Windows PowerShell)

```powershell
# Processa tutti i file markdown in una directory
Get-ChildItem documents\*.md | ForEach-Object {
    python -m pipeline.main $_.FullName
}
```

### Batch Processing (Bash)

```bash
# Processa tutti i file markdown in una directory
for file in documents/*.md; do
    python -m pipeline.main "$file"
done
```

## 🔧 Opzioni Utili

```bash
# Sovrascrivere file esistente
python -m pipeline.main docs/pattern.md --overwrite

# Output in directory personalizzata
python -m pipeline.main docs/pattern.md --output-dir ./my-patterns

# Nome file personalizzato
python -m pipeline.main docs/pattern.md --output-filename my-pattern.md

# Listare pattern esistenti
python -m pipeline.main --list-patterns
```

## 📊 Esempio Completo di Workflow

```bash
# 1. Verifica pattern esistenti
python -m pipeline.main --list-patterns

# Output:
# ================================================================================
#   Existing Patterns
# ================================================================================
#   - factory-method
#   - observer
#   - retrieval-augmented-generation
#   - singleton
# 
# Total: 4 patterns

# 2. Processa nuovo documento
python -m pipeline.main examples/sample-pattern-document.md

# 3. [Segui le istruzioni interattive]

# 4. Verifica che sia stato aggiunto
python -m pipeline.main --list-patterns

# Output:
# Total: 5 patterns  # <-- Aumentato!

# 5. Riavvia il server MCP per caricare il nuovo pattern
```

## ❓ Troubleshooting

### Problema: "PDF extraction requires additional dependencies"

**Soluzione:**

```bash
pip install pypdf2
```

### Problema: "DOCX extraction requires additional dependencies"

**Soluzione:**

```bash
pip install python-docx
```

### Problema: "File already exists"

**Soluzione:**

```bash
# Usa --overwrite per sovrascrivere
python -m pipeline.main docs/pattern.md --overwrite
```

### Problema: JSON non valido in modalità manuale

**Causa:** Hai copiato anche il markdown code block (```json ... ```)

**Soluzione:** Copia **solo** il contenuto JSON, senza i backticks

```json
{
  "name": "Adapter",
  "synonyms": ["Wrapper"],
  ...
}
```

## 🎯 Best Practices

1. **Testa prima con un documento semplice** (usa `examples/sample-pattern-document.md`)
2. **Rivedi sempre le schede generate** prima di committare
3. **Usa nomi file consistenti** (lowercase, hyphen-separated)
4. **Fai backup** della directory resources prima di batch processing
5. **Usa modalità manuale** per maggior controllo sulla qualità

## 📚 Prossimi Passi

- Leggi la documentazione completa: `src/pipeline/README.md`
- Esplora i moduli: `src/pipeline/`
- Personalizza i template: `src/pipeline/pattern_generator.py`
- Modifica il prompt LLM: `src/pipeline/llm_extractor.py`

## 🆘 Supporto

Per problemi o domande:

1. Controlla `src/pipeline/README.md` per documentazione dettagliata
2. Verifica i log di errore nel terminale
3. Apri una issue su GitHub

---

**Fatto! Ora puoi espandere la knowledge base con nuovi design pattern! 🎉**
