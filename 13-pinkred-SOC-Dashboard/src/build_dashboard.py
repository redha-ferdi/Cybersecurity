# Author: Redha Ferdi | Brand: pinkred | 2026
"""Generate a standalone offline SOC dashboard from the common synthetic dataset."""
import argparse, base64, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"12-pinkred-SIEM-Simulator/src"))
from pinkred_siem import load_events,analyze

def render(report):
    template=(HERE/"templates/dashboard.html").read_text(encoding="utf-8")
    css=(HERE/"static/style.css").read_text(encoding="utf-8")
    js=(HERE/"static/app.js").read_text(encoding="utf-8")
    logo=base64.b64encode((ROOT/"assets/pinkred.webp").read_bytes()).decode()
    data=json.dumps(report,ensure_ascii=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    # Replace data last so tokens contained in user input are not treated as placeholders.
    return template.replace("__CSS__",css).replace("__JS__",js).replace("__LOGO__",logo).replace("__DATA__",data)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,default=ROOT/"12-pinkred-SIEM-Simulator/datasets/events.jsonl")
    parser.add_argument("--output",type=Path,default=HERE/"dashboard.html")
    args=parser.parse_args()
    try:
        html=render(analyze(load_events(args.input)))
        args.output.write_text(html,encoding="utf-8")
    except (ValueError,OSError) as exc:parser.exit(2,f"Error: {exc}\n")
    print(args.output)
if __name__=="__main__":main()
