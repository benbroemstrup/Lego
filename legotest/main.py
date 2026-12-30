import csv
def read_csv(datei):
    with open(datei, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        sets = list(reader)
    for s in sets:
        s["wert"] = int(s["wert"])
    return sets

def filtere_teure(sets, grenze: int):
    teure_sets = []
    for set in sets:
        if set["wert"] > grenze:
            teure_sets.append(set)
    return teure_sets

def sortiere_set(sets):
    sets = sorted(sets, key= lambda x: int(x["wert"]), reverse = True)
    return sets

def print_sets(sets):
    for s in sets:
        name = s["name"]
        wert = s["wert"]
        print(f"{name}: {wert} €")

def berechne_summe_sets(sets):
    gesamtwert = 0
    for s in sets:
        gesamtwert += s["wert"]
    return gesamtwert

def speichere_sets(sets, datei):
    with open(datei, 'w', newline='') as csvfile:
        fieldnames = ['name', 'wert']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for set in sets:
            writer.writerow({'name': set["name"], 'wert': set["wert"]})

def main():
    sets = read_csv("sets.csv")
    ordered_sets = sortiere_set(filtere_teure(sets, 50))
    gesamtwert = berechne_summe_sets(ordered_sets)
    print_sets(ordered_sets)
    print(f"Alle zusammen sind  {gesamtwert} wert.")
    speichere_sets(ordered_sets, "teure_sets.csv")

if __name__ == "__main__":
    main()
