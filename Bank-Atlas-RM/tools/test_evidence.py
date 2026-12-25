"""Run locally with Python 3. No network or external dependencies."""
import itertools
import json
import subprocess
import sys
from pathlib import Path
from runpy import run_path

folder = Path(__file__).resolve().parent
script = folder / "check.py"
module = run_path(str(script))
check = module["check"]
register = {line.split(" | ")[0] for line in (folder.parent / "02-RM-Register.txt").read_text().splitlines() if " | " in line}
count = 0
for case, schema in module["FIELDS"].items():
    for values in itertools.product(*(opts + ("unknown", "conflict") for opts in schema.values())):
        facts = dict(zip(schema, values))
        out = check(case, **facts)
        assert all(r in register for r in out["rule"].split(" + ")) and out["next_row"] in register | {None}
        if "conflict" in values or (case == "transfer" and values == ("yes", "no")):
            expected = "Conflict"
        elif case in ("joining", "cashback","guardian"):
            if case == "guardian" and values[0]=="unknown":
                expected = "Unverified"
            elif "no" in values or "etb" in values:
                expected = "Excluded"
            elif "unknown" in values:
                expected = "Unverified"
            else:
                expected = "Supported"
        elif case == "mortgage":
            expected = ("Excluded" if "different" in values or "no" in values else
                        "Unverified" if "unknown" in values else "Supported")
        elif case == "atm":
            expected = ("Excluded" if set(values) & {"different","absent","pending"} else
                        "Supported" if values == ("same","posted") else "Unverified")
        else:
            expected = ("Supported" if values[0] == "yes" else
                        "Excluded" if "no" in values else "Unverified")
        assert out["status"] == expected, (facts, out)
        count += 1
for case in ("mortgage", "atm", "transfer"):
    assert check(case)["status"] == "Unverified"
for malformed in ({"case":"x"}, {"case":"atm","extra":"field"}, {"case":"atm","debit":"other"}):
    try:
        check(**malformed)
    except ValueError:
        pass
    else:
        raise AssertionError("Unexpected input accepted")
assert check("mortgage", application="same",type="same",period="different",accepted="yes")["next_row"] == "M05"
assert check("mortgage", application="same",type="same",period="same",accepted="yes")["next_row"] == "M07"
assert check("atm", posting="posted")["next_row"] == "W08"
assert check("transfer", attempted="yes")["next_row"] == "D08"
result = json.loads(subprocess.check_output([sys.executable, str(script)],input=b'{"case":"transfer","attempted":"yes"}'))
assert result["status"] == "Unverified"
print(count, "categorical combinations and additional input checks passed")
