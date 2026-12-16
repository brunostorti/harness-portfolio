"""Offline, fixed portfolio checks. No project code is executed."""
import argparse
import json
from pathlib import Path
import re
import stat
import sys

MAX_BYTES = 65536
README_SECTIONS = ("problema", "como rodar", "como testar", "limites")
KIND = {"synthetic", "none", "public"}

def read_local(root, name):
    candidate = root / name
    info = candidate.lstat()
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("arquivo não é regular ou é um link")
    with candidate.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("arquivo excede 64 KiB")
    return data.decode("utf-8")

def check_readme(raw):
    headings = {m.strip().casefold() for m in
                re.findall(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", raw, re.M)}
    missing = [x for x in README_SECTIONS if x not in headings]
    return not missing, ("Faltam seções: " + ", ".join(missing)) if missing else "Quatro seções encontradas."

def check_provenance(raw):
    v = json.loads(raw)
    if not isinstance(v, dict) or not isinstance(v.get("kind"), str) or v["kind"] not in KIND:
        return False, "kind precisa ser synthetic, none ou public."
    keys = {"synthetic": ("description",), "none": ("description",),
            "public": ("source", "license", "retrieved_on")}[v["kind"]]
    if any(not isinstance(v.get(k), str) or not v[k].strip() for k in keys):
        return False, "Preencha: " + ", ".join(keys)
    if v["kind"] == "public" and not v["source"].startswith("https://"):
        return False, "source deve ser um link HTTPS."
    return True, "Declaração presente; não comprova licença ou origem."

def evaluate(checks):
    rows = []
    for label, name, check in checks:
        try:
            ok, detail = check()
        except FileNotFoundError:
            ok, detail = False, f"Arquivo ausente: {name}."
        except (OSError, UnicodeError, ValueError, RecursionError):
            ok, detail = False, f"Arquivo inválido ou inacessível: {name}."
        rows.append((label, ok, detail))
    return rows

def render(rows):
    report = ["# Evidências de portfólio", "",
              "Validação local. Não executa código do projeto nem prova prontidão para publicação.", ""]
    for label, ok, detail in rows:
        report.append(f"- **{'OK' if ok else 'FALHA'} · {label}**: {detail}")
    report += ["", "## Próximo passo", "",
               "Revisor: confira a demo, os testes funcionais e a licença separadamente.", ""]
    return "\n".join(report)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="Pasta local escolhida (não passa por subpastas)")
    parser.add_argument("--approve-local", action="store_true",
                        help="Autoriza ler apenas README.md e provenance.json nesta execução")
    args = parser.parse_args(argv)
    if not args.approve_local:
        parser.error("veja o README e use --approve-local para autorizar as duas leituras")
    root = Path(args.project)
    if root.is_symlink() or not root.is_dir():
        parser.error("informe uma pasta existente que não seja um link simbólico")
    rows = evaluate([
        ("README", "README.md", lambda: check_readme(read_local(root, "README.md"))),
        ("Proveniência", "provenance.json", lambda: check_provenance(read_local(root, "provenance.json"))),
    ])
    print(render(rows))
    return 0 if all(row[1] for row in rows) else 1

if __name__ == "__main__":
    sys.exit(main())
