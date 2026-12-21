"""Offline companion analysis. Run with Python 3.10 or newer."""
from pathlib import Path
import csv
with Path(__file__).with_name("comparison.csv").open(newline="") as file:
    values={r["group"]:float(r["value"]) for r in csv.DictReader(file)}

from math import sqrt
def wilson(hits,n,z=1.96):
    if not 0<=hits<=n or n<=0:
        raise ValueError("Invalid sample")
    p=hits/n
    mid=p+z*z/(2*n)
    rad=z*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [(mid+s*rad)/(1+z*z/n) for s in (-1,1)]
for brand in ("Kia","Hyundai"):
    print(brand,format(1-values[brand+" after"]/values[brand+" before"],".2%"),"reduction")
lo,hi=wilson(64,100)
assert lo<.64<hi
print(f"Agreement interval assuming independent posts: {lo:.1%} to {hi:.1%}")
