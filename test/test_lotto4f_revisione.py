"""
Lotto 4f-3: rilievi della revisione del Lotto 4f.

1. Una carta legata a un Apostolo NON scelto (Cittadelle, *Plague Gun*, la Missione *Portale Del Grande Conquistatore*,
   non solo le Oscura Simmetria) resta fuori orientamento: `apostoli_della_carta` la riconosce indipendentemente
   dall'orientamento e serve solo a marcarla, il x10 resta dato come prima.
2. Test di forza: fissano cio' che le mutazioni sopravvissute lasciavano scoperto (fondamentale che non si compone, fattore
   una volta sola in ogni ramo, `fuori_orientamento` nei soli casi giusti).

Stessa impalcatura di `test_lotto4f_valore_strategico.py`: carte clonate dallo stesso modello, la carta che deve perdere e'
inserita PER PRIMA (a parita' di punteggio l'ordinamento stabile la farebbe vincere). Nota: *Apertura Dimensionale*, il
modello dei Doni, e' fondamentale: i cloni vanno forzati con `fondamentale=False`, altrimenti il x100 maschera il confronto.
"""
import io, contextlib, random
from test_lotto4f_valore_strategico import _mod, _clone, _prima_in_classifica, _guerrieri, _speciali, ESPANSIONI


def _cittadelle(*varianti):
    from source.cards.Fortificazione import Fortificazione
    db = _mod("Fortificazione").DATABASE_FORTIFICAZIONI
    out = []
    for nome, apostolo, campi in varianti:
        out.append(Fortificazione.from_dict(_clone(db, "Cittadella Di Algeroth", nome, apostolo_specifico=apostolo,
                                                   corporazione_specifica=f"Seguaci di {apostolo}",
                                                   restrizioni=[f"Solo Seguaci di {apostolo}"],
                                                   keywords=[apostolo, f"Seguace di {apostolo}", "Cittadella", "Fortificazione"], **campi)))
    return out


def test_cittadella_di_apostolo_non_scelto_non_scavalca_quella_scelta():
    sq = _guerrieri("Necromutante", "Legionario di Semai")  # Algeroth, Semai
    carte = _cittadelle(("Fuori", "Semai", dict(fondamentale=True, valore_strategico=10)),
                        ("Scelta", "Algeroth", dict(fondamentale=False, valore_strategico=1)))
    assert _prima_in_classifica(carte, sq, "fortificazione", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelta"


def test_cittadella_senza_keyword_di_apostolo_non_scelto_resta_fuori():
    """Come *Cittadella Di Demnogonis*: keyword vuote, l'Apostolo sta solo in `apostolo_specifico` e nelle restrizioni."""
    sq = _guerrieri("Necromutante", "Tutore")  # Algeroth, Demnogonis
    carte = _cittadelle(("Fuori", "Demnogonis", dict(fondamentale=True, valore_strategico=10)),
                        ("Scelta", "Algeroth", dict(fondamentale=False, valore_strategico=1)))
    carte[0].keywords = []
    assert _prima_in_classifica(carte, sq, "fortificazione", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelta"


def _arti(*varianti):
    from source.cards.Arte import Arte
    db = _mod("Arte").CARTE_ARTE_DATABASE
    return [Arte.from_dict(_clone(db, "Volare", nome, **campi)) for nome, campi in varianti]


def _doni(*varianti):
    from source.cards.Oscura_Simmetria import Oscura_Simmetria
    db = _mod("Oscura_Simmetria").DATABASE_OSCURA_SIMMETRIA
    return [Oscura_Simmetria.from_dict(_clone(db, "Apertura Dimensionale", nome, **campi)) for nome, campi in varianti]


GENERICO = dict(tipo="Dono dell'Oscura Simmetria", apostolo_padre=None, restrizioni=[], keywords=[], fondamentale=False)
ALGEROTH = dict(tipo="Dono degli Apostoli", apostolo_padre="Algeroth", restrizioni=["Solo Seguaci di Algeroth"], keywords=["Seguace di Algeroth"], fondamentale=False)


# -- decisione 2: fondamentale sostituisce il fattore strategico, non si compone ------------------------------------

def test_fondamentale_non_si_compone_con_il_valore_strategico():
    """x100 per entrambe: a parita' vince la prima inserita. Se si componesse, 100*5 contro 100*1,4."""
    carte = _speciali(("Fond_vs1", dict(fondamentale=True, valore_strategico=1)),
                      ("Fond_vs10", dict(fondamentale=True, valore_strategico=10)))
    assert _prima_in_classifica(carte, _guerrieri("Blood Beret"), "speciale", doomtrooper=True) == "Fond_vs1"


def test_generica_fondamentale_non_riceve_un_secondo_x100():
    """Il x100 separato della Generica fondamentale e' stato tolto: Generica e OL fondamentali pesano uguale."""
    carte = _speciali(("OL_fond", dict(fazioni_permesse=["Oscura Legione"], fondamentale=True)),
                      ("Gen_fond", dict(fondamentale=True)))
    assert _prima_in_classifica(carte, _guerrieri("Necromutante"), "speciale", oscura_legione=True) == "OL_fond"


# -- una volta sola in ogni ramo ---------------------------------------------------------------------------------

def test_fattore_una_volta_sola_nell_arte_orientata():
    """Scelta x10*5 = 50 contro Tutte le Discipline x11*5 = 55. Con il fattore doppio la Scelta sale a 250."""
    carte = _arti(("Scelta", dict(disciplina="Mentale", valore_strategico=10, fondamentale=False)),
                  ("Tutte", dict(disciplina="Tutte le Discipline", valore_strategico=10, fondamentale=False)))
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "arte", fratellanza=True, orientamento_arte=["Mentale"]) == "Tutte"


def test_fattore_una_volta_sola_nel_dono_generico():
    """Dono generico x4*5 = 20 contro Dono dell'Apostolo scelto x10*2,6 = 26. Col fattore doppio il generico sale a 100."""
    carte = _doni(("Generico", dict(GENERICO, valore_strategico=10)), ("Scelto", dict(ALGEROTH, valore_strategico=4)))
    assert _prima_in_classifica(carte, _guerrieri("Necromutante"), "oscura_simmetria", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelto"


def test_fattore_una_volta_sola_nella_fratellanza_non_arte():
    """Speciale della Fratellanza x4*5 = 20 contro Generica fondamentale x100. Col fattore doppio: 100, pari, e vince la prima."""
    carte = _speciali(("FR_vs10", dict(fazioni_permesse=["Fratellanza"], valore_strategico=10)),
                      ("Gen_fond", dict(fondamentale=True)))
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "speciale", fratellanza=True) == "Gen_fond"


# -- fuori orientamento: in tutti e soli i casi giusti -------------------------------------------------------------

def test_dono_generico_non_e_fuori_orientamento():
    """Dono generico x4*5 = 20 contro Speciale OL x5: se fosse fuori orientamento scenderebbe a 4."""
    carte = _doni(("Generico", dict(GENERICO, valore_strategico=10)), ("Scelto", dict(ALGEROTH, valore_strategico=1)))
    # Scelto x10*1,4 = 14 < 20: il generico deve restare primo anche con l'orientamento
    assert _prima_in_classifica(carte[::-1], _guerrieri("Necromutante"), "oscura_simmetria", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Generico"


def test_tutte_le_discipline_non_e_fuori_orientamento():
    """Come *Ripudio*: x11*5 = 55 contro una Scelta x10*1,4 = 14; fuori orientamento scenderebbe a 11."""
    carte = _arti(("Scelta", dict(disciplina="Mentale", valore_strategico=1, fondamentale=False)),
                  ("Tutte", dict(disciplina="Tutte le Discipline", valore_strategico=10, fondamentale=False)))
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "arte", fratellanza=True, orientamento_arte=["Mentale"]) == "Tutte"


def test_arte_della_disciplina_scelta_conserva_il_fattore():
    """Scelta x10*5 = 50 contro Tutte x11*1,4 = 15,4: se la Scelta perdesse il fattore scenderebbe a 10."""
    carte = _arti(("Tutte", dict(disciplina="Tutte le Discipline", valore_strategico=1, fondamentale=False)),
                  ("Scelta", dict(disciplina="Mentale", valore_strategico=10, fondamentale=False)))
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "arte", fratellanza=True, orientamento_arte=["Mentale"]) == "Scelta"


def test_dono_dell_apostolo_scelto_conserva_il_fattore():
    """Scelto x10*5 = 50 contro generico x4*5 = 20: se lo Scelto perdesse il fattore scenderebbe a 10."""
    carte = _doni(("Generico", dict(GENERICO, valore_strategico=10)), ("Scelto", dict(ALGEROTH, valore_strategico=10)))
    assert _prima_in_classifica(carte, _guerrieri("Necromutante"), "oscura_simmetria", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelto"


def test_fuori_orientamento_toglie_anche_il_valore_strategico():
    """Due Arti fuori orientamento: entrambe x1 (ne' vs ne' fondamentale). A parita' vince la prima inserita."""
    carte = _arti(("Fuori_vs1", dict(disciplina="Esorcismo", valore_strategico=1, fondamentale=False)),
                  ("Fuori_vs10", dict(disciplina="Esorcismo", valore_strategico=10, fondamentale=False)))
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "arte", fratellanza=True, orientamento_arte=["Mentale"]) == "Fuori_vs1"


def test_carta_fuori_orientamento_resta_selezionabile():
    """Fuori orientamento vuol dire x1, non esclusa: con due posti entrano entrambe."""
    from source.logic.Creatore_Collezione import CollezioneGiocatore
    from source.logic.Creatore_Mazzo import CreatoreMazzo
    carte = _arti(("Fuori", dict(disciplina="Esorcismo", valore_strategico=10, fondamentale=True)),
                  ("Scelta", dict(disciplina="Mentale", valore_strategico=1, fondamentale=False)))
    collezione = CollezioneGiocatore(1)
    for carta in carte:
        collezione.aggiungi_carta(carta, 1)
    random.seed(7)
    with contextlib.redirect_stdout(io.StringIO()):
        scelte = CreatoreMazzo(collezione).seleziona_carte_supporto(
            squadra=_guerrieri("Mistico"), schieramento=[], espansioni_richieste=ESPANSIONI, tipo_carta="arte",
            numero_carte=2, doomtrooper=False, fratellanza=True, oscura_legione=False, orientamento_arte=["Mentale"])
    assert sorted(c.nome for c in scelte) == ["Fuori", "Scelta"]


def test_missione_pesa_il_valore_strategico():
    from source.cards.Missione import Missione
    db = _mod("Missione").DATABASE_MISSIONI
    carte = [Missione.from_dict(_clone(db, "Quindici Minuti Di Fama", n, valore_strategico=v, fondamentale=False))
             for n, v in (("Bassa", 1), ("Alta", 10))]
    assert _prima_in_classifica(carte, _guerrieri("Blood Beret"), "missione", doomtrooper=True) == "Alta"


# -- rilievo 1: carte non Oscura Simmetria legate a un Apostolo ---------------------------------------------------------

def test_apostoli_della_carta_riconosce_tutte_le_forme():
    from source.cards.regole_associazione import APOSTOLI, apostoli_della_carta

    def cittadella(**campi):
        c = _cittadelle(("C", "Semai", {}))[0]
        c.apostolo_specifico, c.keywords, c.restrizioni, c.restrizioni_guerriero = None, [], [], []
        for k, v in campi.items():
            setattr(c, k, v)
        return c

    assert apostoli_della_carta(cittadella()) == ()                                          # nessun legame
    assert apostoli_della_carta(cittadella(apostolo_specifico="Semai")) == ("Semai",)        # Cittadelle
    assert apostoli_della_carta(cittadella(apostolo_padre="Ilian")) == ("Ilian",)            # Oscura Simmetria
    assert apostoli_della_carta(cittadella(keywords=["Seguace di Muawijhe"])) == ("Muawijhe",)
    assert apostoli_della_carta(cittadella(restrizioni=["Solo Seguaci di Semai"])) == ("Semai",)   # Portale Del Grande Conquistatore
    assert apostoli_della_carta(cittadella(restrizioni_guerriero=["Solo Seguaci di Demnogonis"])) == ("Demnogonis",)  # Plague Gun
    assert apostoli_della_carta(cittadella(keywords=["Seguace di tutti gli Apostoli"])) == APOSTOLI  # Orrore-like
    assert apostoli_della_carta(object()) == ()


def test_carta_legata_a_tutti_gli_apostoli_non_e_fuori_orientamento():
    """Come l'Orrore Vesticolare: una carta «di tutti gli Apostoli» non e' mai di un Apostolo non scelto."""
    sq = _guerrieri("Necromutante", "Legionario di Semai")
    carte = _cittadelle(("Scelta", "Algeroth", dict(fondamentale=False, valore_strategico=1)),
                        ("Tutti", "Semai", dict(fondamentale=True, valore_strategico=10)))
    carte[1].apostolo_specifico = None
    carte[1].keywords = ["Seguace di tutti gli Apostoli"]
    carte[1].restrizioni = []
    assert _prima_in_classifica(carte, sq, "fortificazione", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Tutti"


def test_plague_gun_di_apostolo_non_scelto_non_scavalca_un_equipaggiamento_dell_orientamento():
    """*Plague Gun*: l'Apostolo sta solo in `restrizioni_guerriero` («Solo Seguaci di Demnogonis»)."""
    from source.cards.Equipaggiamento import Equipaggiamento
    db = _mod("Equipaggiamento").DATABASE_EQUIPAGGIAMENTO
    sq = _guerrieri("Necromutante", "Tutore")  # Algeroth, Demnogonis
    fuori = Equipaggiamento.from_dict(_clone(db, "Plague Gun", "Fuori", fondamentale=True, valore_strategico=10,
                                             fazioni_permesse=["Oscura Legione"], restrizioni_guerriero=["Solo Seguaci di Demnogonis"]))
    scelta = Equipaggiamento.from_dict(_clone(db, "Plague Gun", "Scelta", fondamentale=False, valore_strategico=10,
                                              fazioni_permesse=["Oscura Legione"], restrizioni_guerriero=["Solo Seguaci di Algeroth"]))
    # «Scelta» di Algeroth: x1 (nessun ramo la premia) ma x5 col fattore; «Fuori» di Demnogonis: x1 (fuori orientamento)
    assert _prima_in_classifica([fuori, scelta], sq, "equipaggiamento", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelta"


def test_missione_di_apostolo_non_scelto_resta_a_x1():
    """*Portale Del Grande Conquistatore* («Solo Seguaci di Algeroth») conta come carta di Algeroth (decisione 2)."""
    from source.cards.Missione import Missione
    db = _mod("Missione").DATABASE_MISSIONI
    sq = _guerrieri("Il Nefarita Di Algeroth")  # Nefarita, Seguace di Algeroth: l'unico tipo di guerriero che la Missione ammette
    def missione(nome, **campi):
        return Missione.from_dict(_clone(db, "Portale Del Grande Conquistatore", nome, fondamentale=False, **campi))
    fuori = missione("Fuori", valore_strategico=10)
    pari = missione("Pari", valore_strategico=2, restrizioni=list(fuori.restrizioni))
    # stessa compatibilita': entrambe di Algeroth. Con Algeroth scelto il fattore pesa (10 > 2), con Semai scelto no: vince la prima inserita.
    assert _prima_in_classifica([pari, fuori], sq, "missione", oscura_legione=True, orientamento_apostolo=["Algeroth"]) == "Fuori"
    assert _prima_in_classifica([pari, fuori], sq, "missione", oscura_legione=True, orientamento_apostolo=["Semai"]) == "Pari"
