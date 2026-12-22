import os
SENTENCE = "At 3 a.m. the mosquito found me like a tiny landlord collecting rent in blood, buzzing, 'You snooze, you lose — literally.'"
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w").write(SENTENCE)
print(SENTENCE)
