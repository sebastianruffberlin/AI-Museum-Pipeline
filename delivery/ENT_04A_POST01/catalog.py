import re, unicodedata
from helpers import normalize
NAME_FIELDS=["preferred_name","alternate_names"]
def vals(x):
    # GND source arrays are already discrete names. Do not split punctuation.
    if isinstance(x,str):
        if x.strip(): yield x
    elif isinstance(x,list):
        for v in x: yield from vals(v)
    elif x is not None: raise ValueError(f"Unexpected name field value: {type(x)}")
def keynorm(s):
    if s.isascii():return re.sub(r"\s+"," ",s.casefold(),flags=0)
    return normalize(s)[0]
def records(row,index):
    for field in NAME_FIELDS:
        for raw in vals(row.get(field)):
            surface=raw.strip()
            yield raw,surface,field
            if index=="gnd_personen" and surface.count(",")==1:
                a,b=(x.strip() for x in surface.split(","))
                if a and b and all(c.isalpha() or c in " -.'’" or unicodedata.category(c).startswith("M") for c in a+" "+b):
                    yield raw,b+" "+a,field+"_inverted"
