import csv
with open(&quot;book.csv&quot;,&quot;r&quot;) as f:
csvr=csv.reader(f)
print(&quot;The contents of files are: &quot;)
for row in csvr:
print(row)
f.close()
with open(&quot;program4.csv&quot;,&quot;r&quot;) as f:
col=csv.reader(f)
print(&quot;\nThe specific columns are: &quot;)
for i in col:
print(i[0],i[1],i[3])
f.close()