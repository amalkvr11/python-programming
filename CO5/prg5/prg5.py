import re
word = input(&quot;Enter the word to search: &quot;)
with open(&quot;demo.txt&quot;, &quot;r&quot;) as f:
text = f.read()
pattern = r&quot;\b&quot; + re.escape(word) + r&quot;\b&quot;
matches = re.findall(pattern, text, re.IGNORECASE)
print(f&quot;Occurrences of &#39;{word}&#39;:&quot;, len(matches))