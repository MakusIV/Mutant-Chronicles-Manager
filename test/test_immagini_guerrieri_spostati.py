"""
Immagini dei guerrieri la cui carta è stata corretta dal Lotto 2.

L'editor (e il resto del progetto) cerca l'immagine di un guerriero in `image/<fazione>/`
con il nome della carta: se si cambia la fazione o il nome di una carta, il file immagine
deve seguirla, altrimenti la carta resta senza figura. Il test prova la ricerca vera,
sui file del repository.
"""

import pytest

from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE
from source.gui.editor_carte_gui import trova_immagine_carta

# chiave nel database -> (fazione attesa, nome del file atteso)
GUERRIERI_CON_IMMAGINE_SPOSTATA = {
    "Valerie Duval": ("Bauhaus", "Valerie_Duval.jpg"),
    # K70: i due Nefariti prendono l'articolo, come gli altri tre
    "Il Nefarita Di Demnogonis": ("Oscura Legione", "Il_Nefarita_Di_Demnogonis.jpg"),
    "Il Nefarita Di Semai": ("Oscura Legione", "Il_Nefarita_Di_Semai.jpg"),
}


@pytest.mark.parametrize("chiave", sorted(GUERRIERI_CON_IMMAGINE_SPOSTATA))
def test_l_immagine_segue_la_fazione_e_il_nome_della_carta(chiave):
    fazione, nome_file = GUERRIERI_CON_IMMAGINE_SPOSTATA[chiave]
    dati = GUERRIERI_DATABASE[chiave]
    assert dati["fazione"] == fazione
    percorso = trova_immagine_carta("Guerriero", chiave, dati)
    assert percorso is not None, f"nessuna immagine trovata per {chiave} in image/{fazione}/"
    assert (percorso.parent.name, percorso.name) == (fazione, nome_file)


def test_i_cinque_nefariti_hanno_il_nome_con_l_articolo_e_l_immagine():
    nefariti = [c for c in GUERRIERI_DATABASE if "Nefarita" in c]
    assert sorted(nefariti) == ["Il Nefarita Di Algeroth", "Il Nefarita Di Demnogonis", "Il Nefarita Di Ilian",
                                "Il Nefarita Di Muawijhe", "Il Nefarita Di Semai"]
    for chiave in nefariti:
        assert GUERRIERI_DATABASE[chiave]["nome"] == chiave
        assert trova_immagine_carta("Guerriero", chiave, GUERRIERI_DATABASE[chiave]) is not None, chiave
