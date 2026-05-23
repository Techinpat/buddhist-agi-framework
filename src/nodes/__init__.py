"""Each module here = one phase of the dependent-origination loop."""

from src.nodes.phassa import phassa_node
from src.nodes.vedana import make_vedana_node
from src.nodes.sanna import make_sanna_node
from src.nodes.sankhara import make_sankhara_node
from src.nodes.sati import make_sati_node
from src.nodes.vinnana_kamma import make_vinnana_kamma_node
from src.nodes.vipaka import make_vipaka_node

__all__ = [
    "phassa_node",
    "make_vedana_node",
    "make_sanna_node",
    "make_sankhara_node",
    "make_sati_node",
    "make_vinnana_kamma_node",
    "make_vipaka_node",
]
