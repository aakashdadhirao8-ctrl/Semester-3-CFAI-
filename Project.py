import os
import time


class MedicalDiagnosisEngine:
    def __init__(self):
        # 1. Internal Knowledge Base: 20 Common Mental Health Conditions & Profiles
        self.disorders = {
            "Major Depressive Disorder (MDD)": {"symptoms": [1, 2, 3, 11], "sleep": ["Hypersomnia", "Severe Insomnia"],
                                                "weight": 0},
            "Generalized Anxiety Disorder (GAD)": {"symptoms": [4, 5, 12, 16],
                                                   "sleep": ["Initial Insomnia", "Restless Sleep"], "weight": 0},
            "Panic Disorder": {"symptoms": [6, 17], "sleep": ["Restless Sleep", "Normal"], "weight": 0},
            "Post-Traumatic Stress Disorder (PTSD)": {"symptoms": [7, 12, 16],
                                                      "sleep": ["Severe Insomnia", "Nightmares"], "weight": 0},
            "Obsessive-Compulsive Disorder (OCD)": {"symptoms": [8, 9], "sleep": ["Initial Insomnia", "Normal"],
                                                    "weight": 0},
            "Attention-Deficit/Hyperactivity Disorder (ADHD)": {"symptoms": [10, 14, 15],
                                                                "sleep": ["Delayed Sleep Phase", "Restless Sleep"],
                                                                "weight": 0},
            "Bipolar I/II Disorder (Manic/Depressive Episodes)": {"symptoms": [1, 2, 13, 14],
                                                                  "sleep": ["Decreased Need for Sleep", "Hypersomnia"],
                                                                  "weight": 0},
            "Social Anxiety Disorder": {"symptoms": [5, 18], "sleep": ["Normal", "Initial Insomnia"], "weight": 0},
            "Insomnia Disorder": {"symptoms": [3, 12], "sleep": ["Severe Insomnia", "Initial Insomnia"], "weight": 0},
            "Hypersomnia / Narcolepsy": {"symptoms": [3, 11], "sleep": ["Hypersomnia"], "weight": 0},
            "Occupational Burnout Syndrome": {"symptoms": [3, 11, 19], "sleep": ["Restless Sleep", "Initial Insomnia"],
                                              "weight": 0},
            "Seasonal Affective Disorder (SAD)": {"symptoms": [1, 11], "sleep": ["Hypersomnia"], "weight": 0},
            "Persistent Depressive Disorder (Dysthymia)": {"symptoms": [1, 3, 11],
                                                           "sleep": ["Restless Sleep", "Hypersomnia"], "weight": 0},
            "Specific Phobia": {"symptoms": [4, 17], "sleep": ["Normal"], "weight": 0},
            "Agoraphobia": {"symptoms": [4, 18], "sleep": ["Normal"], "weight": 0},
            "Illness Anxiety Disorder": {"symptoms": [4, 20], "sleep": ["Initial Insomnia"], "weight": 0},
            "Body Dysmorphic Disorder (BDD)": {"symptoms": [8, 18, 20], "sleep": ["Initial Insomnia"], "weight": 0},
            "Cyclothymic Disorder": {"symptoms": [13, 1], "sleep": ["Decreased Need for Sleep", "Restless Sleep"],
                                     "weight": 0},
            "Acute Stress Disorder": {"symptoms": [7, 12], "sleep": ["Severe Insomnia", "Nightmares"], "weight": 0},
            "Adjustment Disorder": {"symptoms": [1, 4, 19], "sleep": ["Initial Insomnia", "Restless Sleep"],
                                    "weight": 0}
        }

        # Master Symptom Dictionary
        self.symptoms_lookup = {
            1: "Persistent depressed mood, sadness, or emptiness",
            2: "Anhedonia (markedly diminished interest or pleasure in activities)",
            3: "Chronic fatigue, low energy, or sluggishness",
            4: "Excessive, uncontrollable daily worry or apprehension",
            5: "Intense fear of negative evaluation or scrutiny by others",
            6: "Sudden, unexpected panic attacks (racing heart, shortness of breath)",
            7: "Intrusive trauma flashbacks, distressing memories, or nightmares",
            8: "Repetitive, unwanted thoughts or obsessions",
            9: "Compulsive behaviors or mental rituals performed to reduce anxiety",
            10: "Chronic inattention, disorganization, or trouble focusing",
            11: "Significant changes in appetite or weight",
            12: "Psychomotor agitation, irritability, or severe restlessness",
            13: "Periods of abnormally elevated, euphoric, or irritable mood",
            14: "Grandiosity, racing thoughts, or rapid speech",
            15: "Impulsivity or high-risk behaviors",
            16: "Hypervigilance or an exaggerated startle response",
            17: "Physical symptoms of distress (sweating, shaking, choking sensations)",
            18: "Avoidance of social spaces or leaving home",
            19: "Emotional exhaustion, cynicism, or detachment from responsibilities",
            20: "Preoccupation with perceived physical flaws or illnesses"
        }

        # Patient Profile
        self.patient_data = {}

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self, title):
        print("=" * 65)
        print(f"  MEDICAL DIAGNOSIS REASONING ENGINE - {title.upper()}")
        print("=" * 65)

    def run_survey(self):
        self.clear_screen()
        self.print_header("Patient Intake Form")

        # --- 1. STRING INPUTS ---
        self.patient_data['name'] = input("Enter Patient Name/ID: ").strip() or "Anonymous"
        while True:
            try:
                self.patient_data['age'] = int(input("Enter Patient Age: "))
                break
            except ValueError:
                print("Invalid input. Please enter a valid numerical age.")
        self.patient_data['complaint'] = input("Describe the primary psychological concern (Free Text):\n> ")

        # --- 2. SINGLE-OPTION INPUTS (Sleep Cycle Analysis) ---
        self.clear_screen()
        self.print_header("Sleep Cycle Evaluation")
        print("Select the option that best describes the patient's sleep profile over the last 2 weeks:\n")
        print("[1] Initial Insomnia  - Difficulty falling asleep (takes >30-60 mins)")
        print("[2] Severe Insomnia   - Waking frequently, early waking, or getting <4 hours total")
        print("[3] Hypersomnia       - Over-sleeping consistently (>10+ hours/day) yet feeling exhausted")
        print("[4] Decreased Need    - Feeling fully energized with minimal sleep (<4 hours), non-exhausted")
        print("[5] Delayed Phase     - Normal sleep length but highly irregular schedule (e.g., sleeping at 4 AM)")
        print("[6] Nightmares        - Sleep disrupted primarily by vivid, distressing dreams")
        print("[7] Restless Sleep    - Sleep is fitful, broken, tossing/turning, waking unrefreshed")
        print("[8] Normal            - Healthy, structured sleep cycle (7-9 hours, refreshing)")

        sleep_map = {
            "1": "Initial Insomnia", "2": "Severe Insomnia", "3": "Hypersomnia",
            "4": "Decreased Need for Sleep", "5": "Delayed Sleep Phase",
            "6": "Nightmares", "7": "Restless Sleep", "8": "Normal"
        }

        while True:
            choice = input("\nSelect sleep profile option (1-8): ").strip()
            if choice in sleep_map:
                self.patient_data['sleep_profile'] = sleep_map[choice]
                break
            print("Invalid choice. Select a number between 1 and 8.")

        # --- 3. MULTIPLE-OPTION INPUTS (Symptom Selection Matrix) ---
        self.clear_screen()
        self.print_header("Symptom Tracking Matrix")
        print(
            "Identify all presenting symptoms. Enter corresponding numbers separated by commas.\nExample: 1,3,11,12\n")

        for key, val in self.symptoms_lookup.items():
            print(f"[{key:02d}] {val}")

        while True:
            sym_input = input("\nEnter all applicable numbers: ").strip()
            try:
                # Parse inputs, remove duplicates, filter valid keys
                selected_indices = list(set([int(x.strip()) for x in sym_input.split(",") if x.strip()]))
                valid_selections = [x for x in selected_indices if x in self.symptoms_lookup]
                if valid_selections:
                    self.patient_data['symptoms'] = valid_selections
                    break
                else:
                    print("No valid symptom codes were parsed. Try again.")
            except ValueError:
                print("Formatting error. Ensure you use commas between numbers (e.g., 1,4,10).")

        # --- 4. TIMELINE SINGLE-OPTION INPUT ---
        print("\n" + "-" * 65)
        print("What is the clinical duration of these combined clinical signs?")
        print("[1] Less than 2 weeks\n[2] Between 2 weeks and 6 months\n[3] Greater than 6 months")
        while True:
            dur_choice = input("Select duration option (1-3): ").strip()
            if dur_choice in ["1", "2", "3"]:
                self.patient_data['duration'] = dur_choice
                break
            print("Invalid entry. Select 1, 2, or 3.")

    def execute_reasoning_engine(self):
        """Intermediate clinical inference engine mapping rules and scoring weights"""
        print("\nProcessing inputs through internal knowledge libraries...")
        time.sleep(1.5)  # Simulating compiler data crunching

        selected_symptoms = self.patient_data['symptoms']
        sleep_profile = self.patient_data['sleep_profile']
        duration = self.patient_data['duration']

        # Calculate logical correlation matches
        for disorder, criteria in self.disorders.items():
            # Symptom matches
            symptom_matches = set(selected_symptoms).intersection(set(criteria["symptoms"]))
            symptom_score = len(symptom_matches) * 2.5

            # Sleep cycle indicator match
            sleep_score = 0
            if sleep_profile in criteria["sleep"]:
                sleep_score = 3.5
            elif sleep_profile == "Normal" and "Normal" in criteria["sleep"]:
                sleep_score = 1.0

            # Total preliminary weight
            total_weight = symptom_score + sleep_score

            # Duration gating criteria filters
            if duration == "1":  # < 2 weeks
                if disorder in ["Major Depressive Disorder (MDD)", "Generalized Anxiety Disorder (GAD)",
                                "Persistent Depressive Disorder (Dysthymia)"]:
                    total_weight *= 0.4  # Depreciated confidence due to duration criteria
            elif duration == "3":  # > 6 months
                if disorder in ["Generalized Anxiety Disorder (GAD)", "Persistent Depressive Disorder (Dysthymia)",
                                "ADHD"]:
                    total_weight *= 1.3  # Increased confidence vector

            self.disorders[disorder]["weight"] = round(total_weight, 2)

    def generate_clinical_report(self):
        self.clear_screen()
        self.print_header("Diagnostic Reasoning Output")

        print(f"PATIENT DEMOGRAPHICS:\nName: {self.patient_data['name']} | Age: {self.patient_data['age']}")
        print(f"Chief Complaint Summary: {self.patient_data['complaint']}\n")
        print(f"Identified Sleep Abnormality: {self.patient_data['sleep_profile']}")
        print("Identified Presentation Indicators:")
        for sym_id in self.patient_data['symptoms']:
            print(f" - {self.symptoms_lookup[sym_id]}")
        print("=" * 65)
        print("DIFFERENTIAL DIAGNOSTIC PREDICTIONS (Ranked by Weight Index):")
        print(f"{'Psychological Presentation / Condition':<48} | {'Confidence Score'}")
        print("-" * 65)

        # Sort conditions by confidence weight descending
        ranked_diagnoses = sorted(self.disorders.items(), key=lambda x: x[1]["weight"], reverse=True)

        # Display top matches with confidence thresholding
        displayed = 0
        for name, data in ranked_diagnoses:
            if data["weight"] > 2.0 and displayed < 5:  # Cap display to top 5 intermediate differentials
                print(f"{name:<48} | {data['weight']} points")
                displayed += 1

        if displayed == 0:
            print("No matching clinical indicators exceeded diagnostic baseline thresholds.")

        print("=" * 65)
        print(
            "⚠️  CLINICAL DISCLAIMER:\nThis application acts strictly as an intermediate rule-based reasoning engine.\nIt does not replace professional psychiatric or psychological diagnostic criteria.")
        print("=" * 65)


# Entrypoint Execution
if __name__ == "__main__":
    engine = MedicalDiagnosisEngine()
    engine.run_survey()
    engine.execute_reasoning_engine()
    engine.generate_clinical_report()
