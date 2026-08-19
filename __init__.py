"""file_system_organizer — the document file-system product.

The module the organizing/custodian agent runs as: the code that executes the
nine passes (census -> reconcile), the maintenance gates (check_rulebook,
stamp_readmes, gen_map), and `rulebook/` — the shipped instruction base the
agent reads at runtime:

  RULES   principles.md, filing_standard.md, execution_rules.md
  PRIORS  document_universe.md, hephaestus_routing_sections.md

The rulebook is package data, not documentation: the markdown is what does the
work; the code is plumbing around it. Boundary rule: nothing in this module
hardcodes any particular room — every entry point takes the room root (and any
instance file) as an argument.
"""

from pathlib import Path

__version__ = "1.0.0"

RULEBOOK_DIR = Path(__file__).parent / "rulebook"
