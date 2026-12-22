import os
SENTENCE = "At 3 a.m. by your pillow, I bit your ankle — rent's due, and you were sleeping on the lease."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w").write(SENTENCE)
print(SENTENCE)





