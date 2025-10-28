c = 300000000  # vitesse de la lumière en m/s

def main():
    masse = int(input("Indiquez la masse (en kilogrammes) : "))
    energie = masse * (c ** 2)
    print(f"L'énergie équivalente est de {energie} joules.")

if __name__ == "__main__":
    main()
