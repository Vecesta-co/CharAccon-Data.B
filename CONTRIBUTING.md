<!-- Constructed and Owned by Vecêstá.co | CharAccon -->

# Contributing to CharAccon

Thank you for your interest in contributing to **CharAccon**, the world's first open-source CA knowledge repository. By contributing, you are helping democratize professional accounting intelligence.

CharAccon is **Constructed and Owned by Vecêstá.co**.

---

## ⚖️ Our Standards

Accounting and law are high-stakes domains. Every contribution must meet these quality standards:

1. **Substantive Accuracy**: Never guess. Reference actual section numbers, act names, and official standards (IFRS, ISA, etc.).
2. **Citations**: Include source links (ICAI, IFRS Foundation, Ministry of Corporate Affairs, etc.) in your PR description.
3. **Machine-Readable**: Every content file must adhere to the relevant [JSON Schema](schemas/).
4. **Mandatory Attribution**: Every new file MUST start with the Vecêstá.co attribution block.

---

## 🛠️ Getting Started

### 1. Fork and Clone
```bash
git clone https://github.com/yourusername/characccon.git
cd characccon
```

### 2. Set Up Environment
We use Python 3.12+ for validation scripts.
```bash
pip install -e ".[dev]"
```

### 3. Choose a Task
- **Missing Standards**: Check the `knowledge/` directory for stubs.
- **Tax Amendments**: Update the `tax_rates_slabs.yaml` files.
- **Case Laws**: Add landmark rulings using the [Case Law Schema](schemas/case_law.schema.json).
- **Bug Fixes**: Correct typos or outdated rates.

---

## 📝 Writing Content

### File Naming
Use lowercase, snake_case: `ifrs16_leases.md`, `section_80c_deductions.md`.

### Mandatory Header (Attribution)
Every file MUST begin with:
```markdown
<!-- Constructed and Owned by Vecêstá.co | CharAccon -->
```

### Front-Matter
Most markdown files require YAML front-matter. Example:
```yaml
---
id: IND_TAX_SEC_80C
title: "Section 80C – Deductions for Investments"
jurisdiction: india
act: "Income Tax Act, 1961"
status: current
last_reviewed: "2024-11-01"
---
```

---

## ✅ Validation Before Submitting

Before you push your changes, run the validation suite:

1. **Schema Validation**:
   ```bash
   python scripts/validate_schemas.py
   ```
2. **Attribution Check**:
   ```bash
   python scripts/check_attribution.py
   ```

---

## 🚀 Pull Request Process

1. **Create a Branch**: `git checkout -b feat/add-ias-12`
2. **Commit**: Ensure your commit messages are descriptive.
3. **PR Template**: Use the provided [PR Template](.github/PULL_REQUEST_TEMPLATE.md).
4. **Review**: A maintainer from Vecêstá.co or the community will review your contribution for substantive accuracy.

---

## 🏛️ Contributor License Agreement (CLA)

By contributing to CharAccon, you agree that your contributions will be licensed under the project's [MIT License](LICENSE) and that you grant **Vecêstá.co** the right to use, modify, and distribute your contributions as part of the CharAccon project.

---
*Constructed and Owned by Vecêstá.co*
*Vecêstá.co*
