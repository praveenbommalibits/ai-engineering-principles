"""Check six narrowly defined fictional claims with categorical inputs only."""
import json
import sys

MATCH = ("same", "different")
YN = ("yes", "no")
FIELDS = {
    "joining": {"relationship": ("ntb","etb"), "payroll": YN, "window": YN},
    "cashback": {"posted": YN, "category": YN},
    "guardian": {"minor": YN, "authority": YN},
    "mortgage": {"application": MATCH, "type": MATCH, "period": MATCH, "accepted": YN},
    "atm": {"debit": MATCH, "posting": ("posted", "pending", "absent")},
    "transfer": {"submitted": YN, "attempted": YN},
}
CLAIMS = {
    "joining": ("Y06 + Y07 + Y08", "All three fictional joining review conditions are supported.", "Never promise a payment. Ordinary account and reward questions remain independent."),
    "cashback": ("C21 + C22", "The two simulated purchase checks are supported.", "No entitlement or amount follows. This is not a joining offer check."),
    "guardian": ("H01", "The minor-holder route has verified guardian authority for this action.", "No account opening or transaction is authorised."),
    "mortgage": ("M04", "This file satisfies this document requirement.",
                 "One accepted item cannot establish loan approval or a duplicate notice."),
    "atm": ("W07", "This posted reversal is linked to this debit.",
            "No conclusion about coverage, cash received, refund or closure."),
    "transfer": ("D08", "The transfer was submitted.",
                 "Submission does not establish success or failure. Never infer a retry."),
}


def check(case, **facts):
    if not isinstance(case, str) or case not in FIELDS:
        raise ValueError("Unsupported case.")
    schema = FIELDS[case]
    if set(facts) - set(schema):
        raise ValueError("Unexpected input field.")
    f = {k: facts.get(k, "unknown") for k in schema}
    if any(f[k] not in options + ("unknown", "conflict") for k, options in schema.items()):
        raise ValueError("Unsupported input value.")
    rule, claim, limit = CLAIMS[case]

    def result(state, reason, row, next_check):
        return dict(rule=rule, claim=claim, inputs=f, status=state, reason=reason,
                    next_row=row, next_check=next_check, boundary=limit)

    if "conflict" in f.values() or (case == "transfer" and f["submitted"] == "yes"
                                    and f["attempted"] == "no"):
        row, action = {
            "joining": ("Y09", "Resolve conflicting offer inputs before any review."),
            "cashback": ("C23", "Resolve conflicting purchase records with Rewards Operations."),
            "guardian": ("H02", "Ask Guardianship Review to resolve the mandate conflict."),
            "mortgage": ("M05", "Ask Mortgage Review to reconcile the requirement and records."),
            "atm": ("W08", "Ask Account Operations to reconcile the reversal evidence."),
            "transfer": (None, "Reconcile the contradictory submission or attempt records first."),
        }[case]
        return result("Conflict", "The supplied records disagree.", row, action)

    if case == "joining":
        if f["relationship"] == "etb":
            return result("Excluded", "ETB does not match the fictional NTB condition Y06.", "Y09", "Campaign Review handles questions about the offer.")
        if f["payroll"] == "no":
            return result("Excluded", "Recognised payroll is absent under Y07.", "Y10", "Check the credit type with Payroll Operations.")
        if f["window"] == "no":
            return result("Excluded", "The window fails Y08.", "Y11", "Confirm the window with Campaign Review.")
        if f["relationship"] == "unknown":
            return result("Unverified", "Bank relationship at the relevant date is unknown.", "R13", "Verify ETB or NTB with Relationship Services.")
        if f["payroll"] == "unknown":
            return result("Unverified", "Payroll recognition is unknown.", "Y10", "Payroll Operations checks the credit type.")
        if f["window"] == "unknown":
            return result("Unverified", "Offer window is unknown.", "Y11", "Campaign Review verifies the window.")
        return result("Supported", "NTB, recognised payroll and window are supplied.", "Y09", "Send for human campaign review through the approved process.")
    if case == "cashback":
        if "no" in f.values():
            return result("Excluded", "One or both simulated purchase checks fail.", "C23", "Rewards Operations checks the disputed condition.")
        if f["posted"] == "unknown":
            return result("Unverified", "Purchase posting is unknown.", "C33", "Check posting with Card Servicing.")
        if f["category"] == "unknown":
            return result("Unverified", "Category is unknown.", "C34", "Rewards Operations checks the category.")
        return result("Supported", "Posted purchase and qualifying category supplied.", "C23", "Rewards Operations reviews any unresolved reward question.")
    if case == "guardian":
        if f["minor"] == "no":
            return result("Excluded", "This is not the minor route.", "H04", "Check the adult mandate separately with Account Opening.")
        if f["minor"] == "unknown" or f["authority"] == "unknown":
            return result("Unverified", "Holder status or specific authority missing.", "H02", "Verify both before proceeding.")
        if f["authority"] == "no":
            return result("Excluded", "No verified authority for this action.", "H02", "Escalate the authority question to Guardianship Review.")
        return result("Supported", "Minor status and authority for this action supplied.", "H02", "Guardianship Review checks the mandate scope.")

    if case == "mortgage":
        mismatch = [k for k in MATCH_FIELDS if f[k] == "different"]
        if mismatch:
            return result("Excluded", "Different " + ", ".join(mismatch) + ".",
                          "M05", "Ask Mortgage Review to verify the requested item separately.")
        if f["accepted"] == "no":
            return result("Excluded", "The item was explicitly not accepted.",
                          "M05", "Ask Mortgage Review which condition is outstanding.")
        missing = [k for k in MATCH_FIELDS if f[k] == "unknown"]
        if missing:
            return result("Unverified", "Missing match for " + ", ".join(missing) + ".",
                          "M03", "Ask Document Operations to match the file to the requirement.")
        if f["accepted"] == "unknown":
            return result("Unverified", "No explicit acceptance was supplied.",
                          "M05", "Ask Mortgage Review to verify acceptance.")
        return result("Supported", "Application, type and period match with explicit acceptance.",
                      "M07", "If a reminder concerns this exact item, check its timing with Customer Communications.")

    if case == "atm":
        if f["debit"] == "different":
            return result("Excluded", "This reversal belongs to another debit.",
                          "W06", "Ask Account Operations to check the relevant debit separately.")
        if f["posting"] in ("absent", "pending"):
            return result("Excluded", "The reversal is not posted.",
                          "W08", "Ask Account Operations to verify posting and match.")
        if f["posting"] == "posted" and f["debit"] == "same":
            return result("Supported", "Posted reversal explicitly linked to this debit.",
                          "W04", "For a cash dispute, check the dispense record with ATM Operations.")
        return result("Unverified", "The exact debit match or posting status is unknown.",
                      "W08", "Ask Account Operations for both the posting status and debit match.")

    if f["submitted"] == "yes":
        return result("Supported", "Submission was explicitly supplied.",
                      "D08", "Payment Operations can check an unresolved transfer status.")
    if f["submitted"] == "no" or f["attempted"] == "no":
        return result("Excluded", "The supplied facts rule out submission.",
                      None, "Identify the first blocked step before choosing the journey owner.")
    if f["attempted"] == "yes":
        return result("Unverified", "A send was attempted but submission remains unknown.",
                      "D08", "Payment Operations can check unresolved status after the send attempt.")
    return result("Unverified", "No confirmed submission or send attempt.",
                  None, "Ask which step the caller last completed.")


MATCH_FIELDS = ("application", "type", "period")

if __name__ == "__main__":
    try:
        print(json.dumps(check(**json.load(sys.stdin)), ensure_ascii=False))
    except (ValueError, TypeError):
        sys.exit("Invalid categorical input. Check the skill field definitions.")
