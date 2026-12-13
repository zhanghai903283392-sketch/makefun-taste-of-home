import os

LINE = (
    "Mom's braised pork belly: sear it completely dry first, then let caramelized "
    "sugar -- never soy sauce -- paint it mahogany and glossy, and one bite tastes "
    "like Sunday at home."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
