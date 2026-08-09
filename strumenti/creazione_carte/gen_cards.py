import json, re, os

ROOT = "/home/marco/Sviluppo/Mutant-Chronicles-Manager"

INSERT_LINE = {
    "Guerriero": ("source/data_base_cards/Database_Guerriero.py", 6592),
    "Equipaggiamento": ("source/data_base_cards/Database_Equipaggiamento.py", 5851),
    "Speciale": ("source/data_base_cards/Database_Speciale.py", 11626),
    "Fortificazione": ("source/data_base_cards/Database_Fortificazione.py", 1340),
    "Missione": ("source/data_base_cards/Database_Missione.py", 988),
    "Oscura_Simmetria": ("source/data_base_cards/Database_Oscura_Simmetria.py", 2087),
    "Warzone": ("source/data_base_cards/Database_Warzone.py", 683),
    "Reliquia": ("source/data_base_cards/Database_Reliquia.py", 889),
    "Arte": ("source/data_base_cards/Database_Arte.py", 3008),
}

def to_pyliteral(obj):
    """Serializza un dict Python in testo letterale Python (stile file esistenti),
    riusando json.dumps per l'indentazione ricorsiva corretta."""
    text = json.dumps(obj, indent=4, ensure_ascii=False)
    text = re.sub(r'(?<=[:\[,]\s)null(?=[,\n\]}])', 'None', text)
    text = re.sub(r'(?<=[:\[,]\s)true(?=[,\n\]}])', 'True', text)
    text = re.sub(r'(?<=[:\[,]\s)false(?=[,\n\]}])', 'False', text)
    # gestisce anche il caso valore singolo su riga propria (indent) senza , prima
    text = re.sub(r'^(\s*)null(,?)$', r'\1None\2', text, flags=re.MULTILINE)
    text = re.sub(r'^(\s*)true(,?)$', r'\1True\2', text, flags=re.MULTILINE)
    text = re.sub(r'^(\s*)false(,?)$', r'\1False\2', text, flags=re.MULTILINE)
    return text

def entry_block(nome, campi):
    """Genera il blocco testuale `    "Nome": {...},` da inserire nel database."""
    wrapper = {nome: campi}
    text = to_pyliteral(wrapper)
    lines = text.split("\n")
    assert lines[0] == "{" and lines[-1] == "}"
    inner = lines[1:-1]  # righe già indentate di 4 (chiave) / 8 (campi) ecc.
    return "\n".join(inner) + ",\n\n"

def insert_entries(db_key, entries):
    """entries: lista di (nome, campi_dict). Inserisce prima della graffa di chiusura."""
    relpath, expected_line = INSERT_LINE[db_key]
    path = os.path.join(ROOT, relpath)
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    idx = expected_line - 1  # 0-based index della riga "}"
    assert lines[idx].strip() == "}", f"{relpath}: riga {expected_line} non è '}}', trovato: {lines[idx]!r}"
    # L'ultima voce del dizionario originale a volte non ha la virgola finale (era
    # legale essendo l'ultimo elemento): la aggiunge se manca, cercando all'indietro
    # la prima riga non vuota prima della graffa di chiusura.
    j = idx - 1
    while j >= 0 and lines[j].strip() == "":
        j -= 1
    if j >= 0 and lines[j].strip() == "}":
        lines[j] = lines[j].replace("}", "},", 1)
        print(f"  (aggiunta virgola mancante alla riga {j+1})")
    block_text = "".join(entry_block(nome, campi) for nome, campi in entries)
    lines.insert(idx, block_text)
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print(f"[{db_key}] inserite {len(entries)} carte in {relpath} (prima della riga {expected_line})")
