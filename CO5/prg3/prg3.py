import csv
with open(&quot;name.csv&quot;,&#39;r&#39;) as f:
csvr=csv.reader(f)
for row in csvr:
print(row)