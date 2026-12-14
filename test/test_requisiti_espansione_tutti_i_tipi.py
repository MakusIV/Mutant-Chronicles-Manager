"""
`requisiti_espansione` in tutte e nove le classi carta (Lotto E-3): lista di espansioni che devono essere in uso
perche' la carta sia disponibile in un mazzo, vuota per default. Per ogni tipo: dal dizionario del database
all'oggetto (con la fabbrica vera del modulo), `to_dict`/`from_dict`, e il filtro dei mazzi.

Nessun dato e' marcato: l'unica carta con un requisito resta Golgotha [Base].
"""

import copy

import pytest

from conftest import DATABASE, carica_classe, carica_database
from source.cards.Guerriero import ORDINE_ESPANSIONI
from source.logic.Creatore_Mazzo import CreatoreMazzo

TIPI = [riga[0] for riga in DATABASE]

# Fabbrica vera di ogni modulo database: nome carta -> oggetto (passa dal dizionario del database).
FABBRICHE = {
    "Arte": "crea_carta_da_database",
    "Speciale": "crea_carta_da_database",
    "Oscura_Simmetria": "crea_carta_da_database",
    "Fortificazione": "crea_fortificazione_da_database",
    "Reliquia": "crea_reliquia_da_database",
    "Missione": "crea_missione_da_database",
    "Equipaggiamento": "crea_equipaggiamento_da_database",
    "Warzone": "crea_istanza_warzone",
    "Guerriero": "crea_guerriero_da_nome",
}


@pytest.fixture(scope="module")
def creatore():
    return CreatoreMazzo.__new__(CreatoreMazzo)      # il filtro non usa lo stato


def _riga(tipo):
    return next(r for r in DATABASE if r[0] == tipo)


def _classe(tipo):
    _, _, _, modulo_classe, nome_classe = _riga(tipo)
    return carica_classe(modulo_classe, nome_classe)


def _database(tipo):
    _, modulo_db, variabile, _, _ = _riga(tipo)
    return carica_database(modulo_db, variabile), modulo_db


def _to_dict(tipo, carta):
    """`carta.to_dict()`. Difetti noti, NON legati al campo e fuori dal Lotto E: in un oggetto creato da `from_dict`
    Speciale tiene `bersaglio` come stringa e Fortificazione `corporazione_specifica` come stringa, mentre il loro
    `to_dict` chiama `.value`; qui si riportano a valori che `to_dict` accetta."""
    if tipo == "Speciale":
        from source.cards.Speciale import BersaglioSpeciale
        carta.bersaglio = BersaglioSpeciale(carta.bersaglio)
    if tipo == "Fortificazione":
        carta.corporazione_specifica = None
    return carta.to_dict()


# Equipaggiamento: `to_dict` e `from_dict` non sono una l'inversa dell'altra (from_dict legge `statistiche`,
# che to_dict non scrive): difetto noto e fuori dal Lotto E; per quel tipo si verifica solo la chiave scritta.
TIPI_CON_ANDATA_E_RITORNO = [t for t in TIPI if t != "Equipaggiamento"]


def _set(dati):
    return str(getattr(dati["set_espansione"], "value", dati["set_espansione"]))


def _una_carta_fino_a_warzone(tipo):
    """(chiave, dati) della prima carta del tipo con set tra Base e Warzone e senza requisiti."""
    db, _ = _database(tipo)
    return next((k, d) for k, d in db.items()
                if _set(d) in ORDINE_ESPANSIONI[:3] and not d.get("requisiti_espansione"))


@pytest.mark.parametrize("tipo", TIPI)
def test_il_campo_e_vuoto_per_default(tipo):
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    carta = _classe(tipo).from_dict(copy.deepcopy(dati))
    assert carta.requisiti_espansione == []
    assert _to_dict(tipo, carta)["requisiti_espansione"] == []


@pytest.mark.parametrize("tipo", TIPI)
def test_dal_dizionario_del_database_all_oggetto_con_la_fabbrica_vera(tipo, monkeypatch):
    """Una chiave inserita nel dizionario della carta arriva all'oggetto creato dalla fabbrica del modulo."""
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    db, modulo_db = _database(tipo)
    monkeypatch.setitem(db, chiave, {**copy.deepcopy(dati), "requisiti_espansione": ["Inquisition", "Warzone"]})
    modulo = __import__(modulo_db, fromlist=["x"])
    carta = getattr(modulo, FABBRICHE[tipo])(chiave)
    assert carta is not None and carta.requisiti_espansione == ["Inquisition", "Warzone"]


@pytest.mark.parametrize("tipo", TIPI)
def test_to_dict_scrive_il_campo(tipo):
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    carta = _classe(tipo).from_dict({**copy.deepcopy(dati), "requisiti_espansione": ["Mortificator"]})
    assert _to_dict(tipo, carta)["requisiti_espansione"] == ["Mortificator"]


@pytest.mark.parametrize("tipo", TIPI_CON_ANDATA_E_RITORNO)
def test_andata_e_ritorno_conserva_il_campo(tipo):
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    carta = _classe(tipo).from_dict({**copy.deepcopy(dati), "requisiti_espansione": ["Mortificator"]})
    assert _classe(tipo).from_dict(_to_dict(tipo, carta)).requisiti_espansione == ["Mortificator"]


@pytest.mark.parametrize("tipo", TIPI_CON_ANDATA_E_RITORNO)
def test_un_dizionario_senza_la_chiave_resta_valido(tipo):
    """Collezioni salvate prima del campo: `from_dict` non pretende la chiave."""
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    dizionario = _to_dict(tipo, _classe(tipo).from_dict(copy.deepcopy(dati)))
    del dizionario["requisiti_espansione"]
    assert _classe(tipo).from_dict(dizionario).requisiti_espansione == []


@pytest.mark.parametrize("tipo", TIPI)
def test_la_lista_dell_oggetto_non_e_quella_del_database(tipo):
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    dati = {**copy.deepcopy(dati), "requisiti_espansione": ["Warzone"]}
    carta = _classe(tipo).from_dict(dati)
    carta.requisiti_espansione.append("Golgotha")
    assert dati["requisiti_espansione"] == ["Warzone"]


@pytest.mark.parametrize("tipo", TIPI)
def test_il_filtro_esclude_la_carta_se_il_requisito_non_e_soddisfatto(tipo, creatore):
    """Carta del tipo con requisito «Golgotha»: esclusa scegliendo fino a Warzone, inclusa scegliendo Golgotha.
    Senza requisito la stessa carta e' inclusa anche scegliendo solo Warzone (la causa e' il requisito).
    Il set e' un enum in Fortificazione e Reliquia, una stringa negli altri."""
    chiave, dati = _una_carta_fino_a_warzone(tipo)
    classe = _classe(tipo)
    senza = classe.from_dict(copy.deepcopy(dati))
    con = classe.from_dict({**copy.deepcopy(dati), "requisiti_espansione": ["Golgotha"]})
    assert creatore.filtra_carte_per_espansioni([senza], ["Warzone"]) == [senza]
    assert creatore.filtra_carte_per_espansioni([con], ["Warzone"]) == []
    assert creatore.filtra_carte_per_espansioni([con], ["Golgotha"]) == [con]
    assert creatore.filtra_carte_per_espansioni([con], []) == [con]           # lista vuota = tutte


def test_il_requisito_e_su_una_sola_carta_in_tutti_i_database():
    """Nessuna carta nuova marcata dal Lotto E: l'unica resta Golgotha [Base]."""
    marcate = [(tipo, k) for tipo in TIPI for k, d in _database(tipo)[0].items() if d.get("requisiti_espansione")]
    assert marcate == [("Guerriero", "Golgotha")]
