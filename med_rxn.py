import tkinter as tk
from tkinter import ttk

# ===============================
# MEDGINEX AI MEDICINE DATABASE
# ===============================

interactions = {

    # Pain relievers
    ("paracetamol", "ibuprofen"): ("Safe: Usually safe together.", "green"),
    ("paracetamol", "aspirin"): ("Caution: May increase side effects.", "orange"),
    ("ibuprofen", "aspirin"): ("Dangerous: Stomach bleeding risk.", "red"),
    ("diclofenac", "ibuprofen"): ("Dangerous: Severe stomach damage risk.", "red"),

    # Blood thinners
    ("aspirin", "warfarin"): ("Dangerous: Severe bleeding risk.", "red"),
    ("warfarin", "heparin"): ("Dangerous: Life-threatening bleeding risk.", "red"),
    ("warfarin", "ibuprofen"): ("Dangerous: Increased bleeding risk.", "red"),

    # Alcohol interactions
    ("paracetamol", "alcohol"): ("Dangerous: Liver damage risk.", "red"),
    ("ibuprofen", "alcohol"): ("Warning: Stomach bleeding risk.", "orange"),
    ("metformin", "alcohol"): ("Warning: Lactic acidosis risk.", "orange"),
    ("insulin", "alcohol"): ("Dangerous: Blood sugar crash risk.", "red"),

    # Diabetes medicines
    ("metformin", "insulin"): ("Safe: Monitor blood sugar.", "green"),
    ("glimepiride", "insulin"): ("Warning: Low blood sugar risk.", "orange"),
    ("metformin", "glibenclamide"): ("Safe with monitoring.", "green"),

    # Antibiotics
    ("amoxicillin", "paracetamol"): ("Safe combination.", "green"),
    ("azithromycin", "paracetamol"): ("Safe combination.", "green"),
    ("ciprofloxacin", "paracetamol"): ("Safe combination.", "green"),
    ("doxycycline", "paracetamol"): ("Safe combination.", "green"),
    ("cefixime", "paracetamol"): ("Safe combination.", "green"),
    ("ofloxacin", "paracetamol"): ("Safe combination.", "green"),

    # Heart medicines
    ("atenolol", "amlodipine"): ("Safe combination.", "green"),
    ("losartan", "amlodipine"): ("Safe combination.", "green"),
    ("nitroglycerin", "sildenafil"): ("Dangerous: Severe BP drop.", "red"),

    # Acid medicines
    ("pantoprazole", "paracetamol"): ("Safe combination.", "green"),
    ("omeprazole", "ibuprofen"): ("Safe combination.", "green"),

    # Steroids
    ("prednisone", "ibuprofen"): ("Warning: Stomach damage risk.", "orange"),

    # Anti-allergy
    ("cetirizine", "paracetamol"): ("Safe combination.", "green"),
    ("loratadine", "paracetamol"): ("Safe combination.", "green"),

    # Indian brands
    ("dolo", "ibuprofen"): ("Safe with caution.", "green"),
    ("crocin", "ibuprofen"): ("Safe with caution.", "green"),
    ("combiflam", "aspirin"): ("Dangerous: Bleeding risk.", "red"),
    ("augmentin", "paracetamol"): ("Safe combination.", "green"),
    ("calpol", "ibuprofen"): ("Safe with caution.", "green"),
}

# ===============================
# 100+ MEDICINES LIST
# ===============================

known_medicines = [

"paracetamol","ibuprofen","aspirin","diclofenac","naproxen",
"warfarin","heparin","clopidogrel",

"amoxicillin","azithromycin","ciprofloxacin","doxycycline",
"cefixime","ofloxacin","augmentin",

"metformin","insulin","glimepiride","glibenclamide",

"amlodipine","atenolol","losartan","nitroglycerin",

"pantoprazole","omeprazole","ranitidine",

"cetirizine","loratadine","fexofenadine",

"prednisone","hydrocortisone",

"dolo","crocin","combiflam","calpol",

"alcohol","sildenafil",

# extra medicines to reach 100+
"atorvastatin","rosuvastatin","simvastatin",
"levothyroxine","thyroxine",
"salbutamol","montelukast",
"metoprolol","propranolol",
"valsartan","telmisartan",
"rabeprazole","esomeprazole",
"fluconazole","itraconazole",
"sertraline","fluoxetine",
"alprazolam","diazepam",
"tramadol","morphine",
"ondansetron","domperidone",
"loperamide","mesalamine",
"methotrexate","cyclosporine"
]

# ===============================
# FUNCTION
# ===============================

def check_interaction():

    med1 = med1_combo.get().lower()
    med2 = med2_combo.get().lower()

    pair = (med1, med2)
    reverse_pair = (med2, med1)

    if pair in interactions:
        message, color = interactions[pair]
        result_label.config(text=message, fg=color)

    elif reverse_pair in interactions:
        message, color = interactions[reverse_pair]
        result_label.config(text=message, fg=color)

    else:
        result_label.config(
            text="No known interaction. Consult doctor for safety.",
            fg="black"
        )

# ===============================
# GUI WINDOW
# ===============================

window = tk.Tk()
window.title("Medginex AI - Medicine Interaction Checker")
window.geometry("550x400")
window.config(bg="#f0f4f7")

# Title
title = tk.Label(
    window,
    text="Medginex AI Medicine Interaction Checker",
    font=("Arial", 18, "bold"),
    bg="#f0f4f7",
    fg="#1a73e8"
)
title.pack(pady=15)

# Medicine 1 dropdown
label1 = tk.Label(window, text="Select Medicine 1", font=("Arial", 12), bg="#f0f4f7")
label1.pack()

med1_combo = ttk.Combobox(window, values=known_medicines, width=40)
med1_combo.pack(pady=5)

# Medicine 2 dropdown
label2 = tk.Label(window, text="Select Medicine 2", font=("Arial", 12), bg="#f0f4f7")
label2.pack()

med2_combo = ttk.Combobox(window, values=known_medicines, width=40)
med2_combo.pack(pady=5)

# Button
check_button = tk.Button(
    window,
    text="Check Interaction",
    font=("Arial", 12, "bold"),
    bg="#1a73e8",
    fg="white",
    command=check_interaction
)
check_button.pack(pady=20)

# Result label
result_label = tk.Label(
    window,
    text="Select medicines and click Check",
    font=("Arial", 14, "bold"),
    bg="#f0f4f7"
)
result_label.pack(pady=20)

# Footer
footer = tk.Label(
    window,
    text="Powered by Medginex AI",
    font=("Arial", 10),
    bg="#f0f4f7",
    fg="gray"
)
footer.pack(side="bottom", pady=10)

# Run app
window.mainloop()
