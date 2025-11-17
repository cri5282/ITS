"""1. Scrivere un programma che chieda ripetutamente dei numeri finché l’utente non inserisce “Fine”.
Visualizzare la somma di tutti I numeri, il conteggio dei numeri e la media. Inserire controlli sulla correttezza
dei dati inseriti."""

def Esercizio1():
    count = 0
    somma = 0

    while True:
        input_utente = input("Inserire un numero (o 'Fine' per uscire): ")

        if input_utente.lower() == "fine":
            print("\nTerminato inserendo 'Fine'.")
            break
        try:
            numero = int(input_utente)
        except ValueError:
            print(f"Errore: '{input_utente}' non è un numero intero valido. Riprova.")
            continue

        somma += numero
        count += 1

        if count > 0:
            media = somma / count
            print(f"Somma parziale: {somma} | Conteggio: {count} | Media: {media:.2f}\n")
        else:
            print("Nessun numero inserito ancora.\n")

    print("--- Risultati Finali ---")
    if count > 0:
        media = somma / count
        print(f"Somma totale: {somma}\nConteggio totale: {count}\nMedia: {media:.2f}")
    else:
        print("Nessun numero valido è stato inserito.")


"""2.Somma dei numeri pari. Scrivi un programma che chieda all’utente un numero intero positivo n e calcoli la
somma di tutti i numeri pari da 1 a n usando un ciclo for"""
def Esercizio2():
    while True:
        max = int(input("Inserire un numero: "))
        sum = 0
        for num in range(max+1):
            if num %2 == 0:
                sum = sum + num
        print(f"La somma di tutti i numeri pari tra 1 e {max} è: {sum}\n")


if __name__ == "__main__":
    #Esercizio1()
    Esercizio2()