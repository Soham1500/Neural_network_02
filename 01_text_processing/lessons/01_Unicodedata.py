import unicodedata
import sys 

sys.stdout.reconfigure(encoding='utf-8')

text1 = "é"
text2="e\u0301"

print(text1,' ',text2)


normalized1=unicodedata.normalize("NFC",text1)
normalzied2=unicodedata.normalize("NFC",text2)

print(len(normalized1))
print(len(normalzied2))