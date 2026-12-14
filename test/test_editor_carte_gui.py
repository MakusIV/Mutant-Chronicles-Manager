"""
La finestra dell'editor delle carte: la riga «Richiede le espansioni:» (`requisiti_espansione`) per ogni tipologia.
Si prova in un sottoprocesso offscreen (`pilota_editor_gui.py`), su una copia dei database in tmp_path.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("PySide6")

import source.gui.editor_carte_gui as ed

RADICE = Path(__file__).resolve().parents[1]


def carica(percorso, variabile):
    spazio = {}
    exec(compile(percorso.read_text(encoding="utf-8"), str(percorso), "exec"), spazio)
    return spazio[variabile]


@pytest.fixture(scope="module")
def esito(tmp_path_factory):
    cartella = tmp_path_factory.mktemp("database")
    for f in (RADICE / "source/data_base_cards").glob("Database_*.py"):
        shutil.copy(f, cartella / f.name)
    ambiente = {**os.environ, "QT_QPA_PLATFORM": "offscreen", "PYTHONPATH": str(RADICE), "PYTHONDONTWRITEBYTECODE": "1"}
    processo = subprocess.run([sys.executable, str(RADICE / "test" / "pilota_editor_gui.py"), str(cartella)],
                              capture_output=True, text=True, timeout=180, env=ambiente, cwd=RADICE)
    assert processo.returncode == 0, processo.stderr[-800:]
    return json.loads(processo.stdout.strip().splitlines()[-1]), cartella


def test_la_riga_c_e_in_ogni_tipologia_e_riflette_il_database(esito):
    risultato, _ = esito
    visibili = risultato["visibili_per_tipologia"]
    assert set(visibili) == {t.nome for t in ed.TIPOLOGIE}
    for nome, (visibile, spuntate) in visibili.items():
        assert visibile is True, nome
        assert spuntate == [], nome                   # nessuna di queste carte ha requisiti
    assert risultato["golgotha"] == {"visibili": True, "spuntate": ["Inquisition"],
                                     "etichetta": "Compare scegliendo almeno: Inquisition (con le precedenti)"}


def test_l_etichetta_segue_le_caselle(esito):
    risultato, _ = esito
    assert risultato["etichetta_speciale"] == "Compare scegliendo almeno: Mortificator (con le precedenti)"
    assert risultato["etichetta_fortificazione"].startswith("Compare scegliendo almeno: ")


def test_salvataggio_inserisce_la_chiave_nel_punto_giusto(esito):
    risultato, cartella = esito
    assert risultato["salva_abilitato"] is True
    speciali = carica(cartella / "Database_Speciale.py", "DATABASE_SPECIALI")
    chiavi = list(speciali[risultato["primo_speciale"]])
    assert speciali[risultato["primo_speciale"]]["requisiti_espansione"] == ["Mortificator"]
    assert chiavi[chiavi.index("requisiti_espansione") + 1] == "valore_strategico"
    guerrieri = carica(cartella / "Database_Guerriero.py", "GUERRIERI_DATABASE")
    chiavi = list(guerrieri["Mitch Hunter"])
    assert guerrieri["Mitch Hunter"]["requisiti_espansione"] == ["Warzone"]
    assert chiavi[chiavi.index("requisiti_espansione") - 1] == "restrizioni"


def test_lista_vuota_non_inserisce_e_svuotare_scrive_lista_vuota(esito):
    risultato, cartella = esito
    guerrieri = carica(cartella / "Database_Guerriero.py", "GUERRIERI_DATABASE")
    assert "requisiti_espansione" not in guerrieri["Billy"]
    assert guerrieri["Golgotha"]["requisiti_espansione"] == []


def test_la_riga_dei_requisiti_non_allarga_il_pannello(esito):
    """Su una sola riga le cinque caselle portavano il pannello centrale a 612 px e restringevano albero e immagine
    (previsti 320/510/320 a finestra appena aperta, qui 1150 px di larghezza)."""
    albero, pannello, immagine = esito[0]["larghezze"]
    assert pannello <= 540 and albero >= 300 and immagine >= 300, (albero, pannello, immagine)
