"""Pilota la finestra dell'editor carte (offscreen) dentro un exec() sostituito e stampa un JSON con l'esito.
Lanciato come sottoprocesso da test_editor_carte_gui.py: un QApplication non puo' convivere nello stesso
processo con il QCoreApplication degli altri test GUI. Argomento: cartella dei database da usare."""
import json
import sys
from pathlib import Path

import source.gui.editor_carte_gui as ed
from PySide6.QtWidgets import QApplication, QCheckBox, QLabel, QMessageBox, QPushButton, QSplitter, QTreeWidget

ed.CARTELLA_DATABASE = Path(sys.argv[1])
QMessageBox.warning = staticmethod(lambda *a, **k: None)
risultato = {}


def pilota():
    finestra = next(w for w in QApplication.topLevelWidgets() if w.isVisible())
    albero = finestra.findChild(QTreeWidget)
    caselle = {c.text(): c for c in finestra.findChildren(QCheckBox) if c.text() in ed.ORDINE_ESPANSIONI}
    salva = next(b for b in finestra.findChildren(QPushButton) if b.text() == "Salva modifiche")

    def seleziona(tipologia, chiave):
        for i in range(albero.topLevelItemCount()):
            nodo = albero.topLevelItem(i)
            for j in range(nodo.childCount()):
                if nodo.child(j).data(0, 0x100) == (tipologia, chiave):
                    albero.setCurrentItem(nodo.child(j))
                    return
        raise KeyError(chiave)

    def spuntate():
        return [nome for nome, c in caselle.items() if c.isChecked()]

    def etichetta():
        return next(l.text() for l in finestra.findChildren(QLabel) if l.text().startswith(("Compare", "Mai disponibile")))

    risultato["larghezze"] = finestra.findChild(QSplitter).sizes()      # la riga delle caselle non deve allargare il pannello
    primo = {t.nome: next(iter(ed.carica_database(t))) for t in ed.TIPOLOGIE}

    seleziona("Guerriero", "Golgotha")
    risultato["golgotha"] = {"visibili": caselle["Base"].isVisibleTo(finestra), "spuntate": spuntate(), "etichetta": etichetta()}
    risultato["visibili_per_tipologia"] = {}
    for nome, chiave in primo.items():
        seleziona(nome, chiave)
        risultato["visibili_per_tipologia"][nome] = [caselle["Base"].isVisibleTo(finestra), spuntate()]
    seleziona("Fortificazione", primo["Fortificazione"])       # nei dizionari dei database il set e' sempre una stringa
    risultato["etichetta_fortificazione"] = etichetta()
    seleziona("Speciale", primo["Speciale"])
    caselle["Mortificator"].setChecked(True)
    risultato["etichetta_speciale"] = etichetta()
    risultato["salva_abilitato"] = salva.isEnabled()
    salva.click()                                              # chiave assente: inserita prima di valore_strategico
    seleziona("Guerriero", "Mitch Hunter")
    caselle["Warzone"].setChecked(True)
    salva.click()                                              # chiave assente nei Guerrieri: dopo restrizioni
    seleziona("Guerriero", "Billy")
    salva.click()                                              # nessuna modifica: il pulsante e' spento, non scrive
    caselle["Base"].setChecked(True)
    caselle["Base"].setChecked(False)
    salva.click()                                              # lista vuota su chiave assente: non deve inserire nulla
    seleziona("Guerriero", "Golgotha")
    caselle["Inquisition"].setChecked(False)
    salva.click()                                              # svuotata con la chiave presente: [] (non toglie la chiave)
    risultato["primo_speciale"] = primo["Speciale"]
    risultato["ok"] = True


QApplication.exec = lambda *a: (pilota(), 0)[1]
ed.avvia_interfaccia()
print(json.dumps(risultato))
