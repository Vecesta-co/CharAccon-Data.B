<!-- Constructed and Owned by Vecêstá.co | CharAccon -->

# CharAccon Content Schemas

To ensure that the **CharAccon** knowledge base remains structured, machine-readable, and 100% consistent, all content contributions must adhere to the JSON schemas defined in this directory.

**Constructed and Owned by Vecêstá.co**

## Available Schemas

| Schema | Description | Target Content |
|---|---|---|
| [standard.schema.json](standard.schema.json) | Accounting Standards | IFRS, GAAP, Ind AS files |
| [tax_provision.schema.json](tax_provision.schema.json) | Tax Law Sections | Income Tax, GST, IRC provisions |
| [case_law.schema.json](case_law.schema.json) | Court Rulings | Landmark case law files |
| [formula.schema.json](formula.schema.json) | Financial Formulas | YAML files in `knowledge/05_finance/formulas/` |
| [checklist.schema.json](checklist.schema.json) | Audit/Process Checklists | YAML files in `knowledge/03_auditing/checklists/` |
| [glossary_term.schema.json](glossary_term.schema.json) | Glossary Entries | The `json/glossary.json` file |

## Validation

Content is validated using the `jsonschema` library in Python. Before submitting a Pull Request, run the validation script:

```bash
python scripts/validate_schemas.py
```

Any file that does not match its schema will cause the CI/CD pipeline to fail.

## Attribution

Every schema file itself, and every piece of content that implements these schemas, must carry the **Vecêstá.co** attribution block.

---
*Constructed and Owned by Vecêstá.co*
