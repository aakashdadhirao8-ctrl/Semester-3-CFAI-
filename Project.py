import tkinter as tk


sleep_quality = sleep_var.get()
sleep_note = ""

if sleep_quality == "Poor" or sleep_quality == "Very Poor":
        sleep_note = "Sleep quality may be affecting emotional stability and cognitive health."

    # =========================
    # Output Result
    # =========================

result_box.insert(tk.END, "===== MEDICAL DIAGNOSIS REPORT =====\n\n")

result_box.insert(tk.END, f"Patient Name: {name}\n")
result_box.insert(tk.END, f"Age: {age}\n")
result_box.insert(tk.END, f"Stress Level: {stress_level}\n")
result_box.insert(tk.END, f"Sleep Quality: {sleep_quality}\n\n")

result_box.insert(tk.END, "Selected Symptoms:\n")

for item in selected_symptoms:
    result_box.insert(tk.END, f"• {item}\n")

    result_box.insert(tk.END, "\n")

    result_box.insert(tk.END, f"Overall Severity Level: {severity}\n\n")

    if len(diagnosis) > 0:
        result_box.insert(tk.END, "Possible Diagnosis:\n")

        for item in diagnosis:
            result_box.insert(tk.END, f"• {item}\n")
    else:
        result_box.insert(tk.END, "No major mental health indicators detected.\n")

    result_box.insert(tk.END, "\n")

    if sleep_note != "":
        result_box.insert(tk.END, "Sleep Observation:\n")
        result_box.insert(tk.END, sleep_note + "\n\n")

    notes = notes_box.get(1.0, tk.END)

    result_box.insert(tk.END, "Additional Notes Provided:\n")
    result_box.insert(tk.END, notes + "\n")

    result_box.insert(tk.END, "\n")

    result_box.insert(
        tk.END,
        "DISCLAIMER: This software provides educational-level reasoning only and is not an official medical diagnosis system. Consult a licensed mental health professional for accurate evaluation."
    )

# =========================
# Clear Function
# =========================


def clear_all():

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

    notes_box.delete(1.0, tk.END)
    result_box.delete(1.0, tk.END)

    stress_var.set("Moderate")
    sleep_var.set("Good")

    for var in symptoms.values():
        var.set(0)
