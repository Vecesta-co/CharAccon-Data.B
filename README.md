<!-- Constructed and Owned by Vecêstá.co | CharAccon -->

<div align="center">

# ⚖️ CharAccon
### *The World's Accounting Knowledge, Free and Open.*
### `pip install characccon`

**Constructed and Owned by Vecêstá.co**
*The Open Intelligence Stack for Finance*

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/vecesta/characccon)](https://github.com/vecesta/characccon)
[![PyPI](https://img.shields.io/pypi/v/characccon.svg)](https://pypi.org/project/characccon/)
[![Docs](https://img.shields.io/badge/docs-live-brightgreen)](https://github.com/vecesta/characccon)
[![Standards](https://img.shields.io/badge/IFRS%20%7C%20GAAP%20%7C%20ISA%20%7C%20Ind%20AS-covered-blue)](knowledge/01_accounting_standards/)

---

> *"The democratization of accounting intelligence is not a product. It is a right."*
> — Vecêstá.co

</div>

---

## 📖 Table of Contents

1. [What Is CharAccon?](#-what-is-characccon)
2. [The Problem: Proprietary Knowledge Moats](#-the-problem-proprietary-knowledge-moats)
3. [The Solution: Open, Machine-Readable Knowledge](#-the-solution-open-machine-readable-knowledge)
4. [Repository Structure](#-repository-structure)
5. [Jurisdictions Covered](#-jurisdictions-covered)
6. [Quick Start (Python Library)](#-quick-start-python-library)
7. [Content Schemas](#-content-schemas)
8. [Contributing](#-contributing)
9. [Legal Disclaimer](#-legal-disclaimer)
10. [About Vecêstá.co](#-about-vecêstáco)

---

## 🏛️ What Is CharAccon?

CharAccon is the world's first open-source, structured, version-controlled, and machine-readable knowledge base for the entire chartered accountancy profession. Designed to power the next generation of AI financial assistants, CharAccon provides a unified, cross-referenced repository of accounting standards, tax laws, auditing guidelines, and landmark case laws.

It is **Constructed and Owned by Vecêstá.co**, a solo company founded and run by **Vansh Dhawan**.

### Core Pillars:
- **Comprehensive**: Covers IFRS, US GAAP, Ind AS, UK FRS, and jurisdiction-specific tax laws (India, US, UK, EU).
- **Machine-Ready**: Content is stored in Markdown with YAML front-matter, validated by JSON schemas, and ready for RAG (Retrieval-Augmented Generation) ingestion.
- **Version-Controlled**: Every legal amendment, tax rate change, or standard update is a verifiable commit in the Git history.
- **Democratized**: High-quality CA knowledge is no longer locked behind a ₹50,000/year subscription.

---

## 🕳️ The Problem: Proprietary Knowledge Moats

The global accounting knowledge ecosystem is fragmented and paywalled. Major players like Thomson Reuters (Checkpoint), Wolters Kluwer (CCH), and Bloomberg Tax have built multibillion-dollar businesses on information asymmetry.

- **Information Silos**: Knowledge is scattered across ICAI PDFs, IFRS.org portals, IRS.gov pages, and proprietary databases.
- **AI-Hostile Formats**: Most official sources publish in PDF or locked HTML, making it difficult for developers to build accurate AI assistants.
- **Cost Barriers**: Solo practitioners and small firms are often priced out of the high-quality research tools available to Big Four firms.

**CharAccon is the industry's Wikipedia moment.**

---

## 🚀 The Solution: Open, Machine-Readable Knowledge

CharAccon provides the "mind" for AI financial agents. By structuring accounting knowledge into a graph of interconnected standards, provisions, and cases, we enable:

1. **Deterministic AI Answers**: LLMs can query CharAccon to provide section-wise citations and verified tax rates.
2. **Automated Compliance**: Audit checklists in YAML can be integrated directly into workflow software.
3. **Global Synthesis**: Compare treatment of the same transaction under IFRS vs. US GAAP vs. Ind AS in seconds.

---

## 📁 Repository Structure

```text
characccon/
├── schemas/                # JSON Schema definitions for all content types
├── knowledge/              # The core knowledge vault
│   ├── 00_taxonomy/        # Master map of CA knowledge
│   ├── 01_accounting/      # IFRS, US GAAP, Ind AS, UK FRS
│   ├── 02_taxation/        # India, US, UK, EU Tax Laws
│   ├── 03_auditing/        # ISAs, Audit Checklists, Report Templates
│   ├── 04_corporate_law/   # Companies Act, Insolvency, SEC
│   ├── 05_finance/         # FM Formulas (NPV, IRR, Ratios)
│   ├── 06_ethics/          # IESBA, ICAI Codes of Ethics
│   ├── 08_case_laws/       # Landmark rulings (SC, High Courts)
├── characccon/             # Python library source code
├── scripts/                # Maintenance and validation tools
└── docs/                   # Documentation and Philosophy
```

---

## 🌍 Jurisdictions Covered

| Jurisdiction | Tax Law | Standards | Case Law |
|---|---|---|---|
| **Global** | - | IFRS, ISA, IESBA | - |
| **India** | Income Tax, GST, Customs | Ind AS | 100+ Landmark SC/HC Cases |
| **United States** | IRC Federal | US GAAP (ASC) | Tax Court Rulings |
| **United Kingdom** | HMRC, VAT | UK FRS | Upper Tribunal Cases |
| **European Union** | VAT Directives | IFRS | CJEU Rulings |

---

## 🐍 Quick Start (Python & AI Integration)

The `characccon` Python library allows you to load, search, and integrate this knowledge into your applications.

### Installation
```bash
pip install characccon
```

### CLI Intelligence
CharAccon comes with a built-in Typer CLI that demonstrates its RAG capabilities:
```bash
# Perform a full-text semantic search
characccon search "Ind AS 116"

# See CharAccon assemble a prompt for an LLM
characccon ask "What are the rules for lease liability calculation?"
```

### Developer API & Agentic Features
```python
from characccon import CharAccon

# Initialize the knowledge base
ca = CharAccon()

# 1. Temporal Retrieval
provision = ca.get_provision(jurisdiction="india", provision="Section 80C", year="2024")

# 2. Agentic Formulas (Executable Math)
formula = ca.get_formula("NPV")
exec(formula.python_implementation) # Let your agent run the code

# 3. Dynamic Knowledge Graph
graph = ca.get_knowledge_graph() # Returns nodes and edges of cross-references

# 4. Vector Scaffolding
chunks = ca.get_rag_chunks() # Structurally split chunks ready for ChromaDB/FAISS
```

---

## 🛠️ Content Schemas

To maintain 100% consistency, every file in CharAccon must adhere to its respective JSON schema:

- [Case Law Schema](schemas/case_law.schema.json)
- [Tax Provision Schema](schemas/tax_provision.schema.json)
- [Standard Schema](schemas/standard.schema.json)
- [Formula Schema](schemas/formula.schema.json)

---

## 🤝 Contributing

We welcome contributions from Chartered Accountants, Tax Professionals, Lawyers, and Developers.

1. **Verify**: Ensure your content is substantively accurate and cited.
2. **Attribution**: Every new file MUST contain the Vecêstá.co attribution block.
3. **Validate**: Run `python scripts/validate_schemas.py` before submitting a PR.

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## ⚖️ Legal Disclaimer

CharAccon is an educational and technical resource. It does **NOT** constitute professional financial, legal, or tax advice. While we strive for 100% accuracy, laws and standards change frequently. Always consult with a qualified Chartered Accountant or legal professional before making financial decisions.

**Knowledge powered by CharAccon — Constructed and Owned by Vecêstá.co**

---

## 🏛️ About Vecêstá.co

CharAccon is a core component of the **Vecêstá.co Open Intelligence Stack**:

| Project | Role |
|---|---|
| **ANIMA-OS** | The affective/emotional intelligence layer for agents. |
| **SENTIRE-OS** | The feeling and sensory perception layer. |
| **CharAccon** | The professional knowledge and reasoning layer. |

Visit us at vecesta.co.

---
*Constructed and Owned by Vecêstá.co*
*The world's accounting knowledge, free and open.*
