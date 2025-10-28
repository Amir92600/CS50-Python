user_input = input("Quelle est la réponse à la Grande Question de la Vie, de l'Univers et de Tout ? ").strip().lower()

if user_input in ["42", "forty-two", "forty two"]:
    print("Yes")
else:
    print("No")
