#!/usr/bin/env python3
"""Mechanical policy filter for competitor-ad-library (Filter A).
Input CSV columns: id,platform,field,text  (platform: google_rsa|google_rda|meta; field: headline|long_headline|description|path|primary_text|business_name)
Usage: python3 check_ads.py ads.csv [--netembark] > checked.csv
"""
import csv, re, sys
LIMITS = {
 ("google_rsa","headline"):30, ("google_rsa","description"):90, ("google_rsa","path"):15,
 ("google_rda","headline"):30, ("google_rda","long_headline"):90, ("google_rda","description"):90, ("google_rda","business_name"):25,
 ("meta","primary_text"):125, ("meta","headline"):40, ("meta","description"):30,
}
SOFT = {"meta"}  # Meta lengths are truncation guidance, flagged not rejected
BAN_ALL = [(r"\b(#1|number one|best in)\b","unverified superlative - needs proof"),(r"!!|\?\?|[A-Z]{6,}","excessive punctuation/caps"),(r"\bguarantee[ds]?\b.*\b1[2-6]\s?%|\b1[2-6]\s?%.*\bguarantee","12-16% presented as a guarantee")]
BAN_NE = [(r"\$\s?\d|\bprice[sd]?\b|\bpricing\b|\bper month\b|/mo\b|\bcost[s]? only\b","pricing on a Netembark asset"),(r"premier partner(?!\s*2016)","current Premier claim - use 'Google Premier Partner 2016-2023, verified Google Partner today'")]
def main():
    ne = "--netembark" in sys.argv
    r = csv.DictReader(open(sys.argv[1], newline="", encoding="utf-8"))
    w = csv.writer(sys.stdout); w.writerow(["id","platform","field","chars","limit","status","reasons","text"])
    for row in r:
        p, f, t = row["platform"].strip(), row["field"].strip(), row["text"].strip()
        lim = LIMITS.get((p,f)); n = len(t); reasons = []
        if lim and n > lim: reasons.append(f"over {lim} chars" + (" (truncates)" if p in SOFT else ""))
        for pat,msg in BAN_ALL + (BAN_NE if ne else []):
            if re.search(pat, t, re.I if "A-Z" not in pat else 0): reasons.append(msg)
        hard = [x for x in reasons if "truncates" not in x]
        w.writerow([row["id"],p,f,n,lim or "",("REJECT" if hard else ("FLAG" if reasons else "PASS")),"; ".join(reasons),t])
if __name__ == "__main__": main()
