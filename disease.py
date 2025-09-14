patients = eval(input("patients = "))
search_disease = input("search_disease = ")

result = [p["Name"] for p in patients if p["Disease"] == search_disease]

print("Patients with", search_disease + ":", result)
