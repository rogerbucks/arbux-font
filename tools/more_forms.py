"""Further forms of letters that alphabet() has already drawn, for scripts where a letter changes when it joins the next one."""
from alphabet import alphabet, table


def add_forms(module, end, text, **settings):
    """Adds the form uniXXXX.end of each letter in text to a script module that alphabet() has filled. The forms get no code of their own: the module's FEATURES must choose them.

    text: "code / form in the commands of alphabet.py / plain words", one line per letter. settings: the ones the module gave to alphabet()."""
    forms, _ = table(text); made = {}; full = {k: module[k] for k in ("zone", "anchors", "bare") if k in module}
    alphabet(made, forms, marks={0: ("bot", "", "")}, **settings)               # with a mark, so that every form gets places for signs
    pick = lambda key, name: made[key] if name.endswith("." + end) else full[key]; plain = lambda name: name.removesuffix("." + end)
    module["LETTERS"].update({f"{n}.{end}": (None, form) for n, (_, form) in made["LETTERS"].items()})
    module["TUCK"].update({f"{n}.{end}": v for n, v in made["TUCK"].items()})
    module["zone"] = lambda name, P: pick("zone", name)(plain(name), P)
    module["anchors"] = lambda name, P, st, given: pick("anchors", name)(plain(name), P, st, given)
    if "BARE" in module:                                                        # letters that join along a line
        module["BARE"].update({f"{n}.{end}": f"{n}.{end}" for n in made["BARE"]}); module["bare"] = lambda name, P: pick("bare", name)(plain(name), P)
    return forms


def halves(module, joiner, text, **settings):
    """A letter, the joining sign and another letter show as the half form of the first and the whole second letter, as in both Gondi scripts."""
    forms = add_forms(module, "half", text, **settings); letters = " ".join(f"uni{u:04X}" for u in forms)
    rules = "".join(f" sub uni{u:04X}' uni{joiner:04X}' @joining by uni{u:04X}.half;\n" for u in forms)
    module["FEATURES"] = module.get("FEATURES", "") + f"@joining = [{letters}];\nfeature half {{\n{rules}}} half;\n"
