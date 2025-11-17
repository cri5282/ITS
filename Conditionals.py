from tokenize import String
from turtledemo.paint import switchupdown


def Esercizio1():
    sum = ""
    try:
        x = float(input("Enter the first number: "))
        y = float(input("Enter the second number: "))
    except:
        print("String entered error")
        sum = "None"

    if sum != "None":
        sum = x + y
        print(x, "+", y, " = ", sum)
    return None


def Esercizio2():
    div = ""
    try:
        x = float(input("Enter the first number: "))
        y = float(input("Enter the second number: "))
    except ValueError as e:
        print(f"Error, the number inserted doesn't match the type of the variable: {e}")
        div = "None"

    if div != "None":
        try:
            div = x/y
        except ZeroDivisionError as e:
            print(f"Error, can't divide by 0: \n{e}")
            div = "None"
        if div != "None":
            print(x, "/", y, " = ", div)
    return None

def Esercizio4():
    while True:
        costo = 0.00
        ore = 0
        fascia= ""

        try:
            ore = int(input("Inserire il numero di ore : "))
            fascia = str(input("Inserire il nome della fascia in cui ci si trova: ")).lower()
        except ValueError as e:
            print(f"Errore, inserisci dei formati validi (1° intero e 2° stringa):\n{e}")

        if fascia == "giorno":
            costo = ore * 10
            print(f"Il costo per della tua sosta è di: {costo}€\n\n")
        elif fascia == "notte":
            costo = ore * 15
            print(f"Il costo per della tua sosta è di: {costo}€\n\n")
        else:
            print("Errore, inserire un nome di fascia oraria valido\n\n")

def Esercizio5():
    while True:
        velocità = 0

        try:
            velocità = int(input("Inserire la velocità del veicolo : "))
        except ValueError as e:
            print(f"Errore, inserire una velocità valida (intero):\n{e}")

        match velocità:
            case velocità if velocità<50:
                print("Vai troppo piano\n")
            case velocità if 50 <= velocità <= 130:
                print("Velocità regolare\n")
            case velocità if velocità > 130:
                print("Limite superato!\n")

def Esercizio6():
    giorno = ""

    while giorno != 0:
        try:
            giorno = int(input("Inserire il giorno della settimana (0->Per Uscire, 1->Lunedì, 2->Martedì, ..., 7->Domenica): "))
        except Exception as e:
            print(f"Errore, inserire un giorno della settimana valido (intero tra 1 e 7):\n{e}")

        try:
            match giorno:
                case 1:
                    print("Lunedì\n")
                case 2:
                    print("Martedì\n")
                case 3:
                    print("Mercoledì\n")
                case 4:
                    print("Giovedì\n")
                case 5:
                    print("Venerdì\n")
                case 6:
                    print("Sabato\n")
                case 7:
                    print("Domenica\n")
                case giorno if giorno not in {1,2,3,4,5,6,7}:
                    raise ValueError
        except ValueError as e:
            print(f"Error, tipo di dato invalido: {e}\n")

def Esercizio7():
    while True:
        num = 0

        try:
            num = int(input("Inserire il numero: "))
        except ValueError as e:
            print(f"Errore, inserire un tipo di valore valido (intero):\n{e}")

        if num>=10 and num<=50:
            print(f"Il numero {num} E' compreso tra 10 e 50\n")
        else:
            print(f"Il numero {num} NON E' compreso tra 10 e 50\n")

def Esercizio8():
    while True:
        num = ""

        try:
            num = int(input("Inserire il numero: "))
        except ValueError as e:
            print(f"Errore, inserire un tipo di valore valido (intero):\n{e}")
        try:
            match num:
                case num if num%3==0 and num%5==0:
                    print(f"{num} E' multiplo di 3 e di 5\n")
                case num if num%3==0:
                    print(f"{num} E' multiplo di 3\n")
                case num if num%5==0:
                    print(f"{num} E' multiplo di 5\n")
                case num if num%3!=0 and num%5!=0:
                    print(f"{num} NON E' multiplo di 3 e di 5\n")
        except Exception as e:
            print(f"Errore nel calcolo di eventuali multipli: {e}\n")


if __name__ == "__main__":
    #Esercizio1()
    #Esercizio2()
    #Esercizio4()
    #Esercizio5()
    #Esercizio6()
    #Esercizio7()
    Esercizio8()