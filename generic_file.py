import json

FILENAME = 'tasks.json'

def load_tasks():
    """Carica la lista di task da file JSON, o ne crea una nuova se il file non esiste."""
    try:
        with open(FILENAME, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks(tasks):
    """Salva la lista di task sul file JSON."""
    with open(FILENAME, 'w') as file:
        json.dump(tasks, file, indent=2)

def add_task(tasks):
    """Aggiunge un nuovo task alla lista."""
    task = input("Nuovo task: ")
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{task}' aggiunto alla lista.")

def view_tasks(tasks):
    """Mostra tutti i task con il loro indice."""
    if not tasks:
        print("Nessun task nella lista.")
    else:
        print("Lista dei task:")
        for i, t in enumerate(tasks, 1):
            print(f"  {i}. {t}")

def remove_task(tasks):
    """Rimuove un task dato il suo indice."""
    view_tasks(tasks)
    if tasks:
        try:
            idx = int(input("Indice del task da rimuovere: ")) - 1
            removed = tasks.pop(idx)
            save_tasks(tasks)
            print(f"Task '{removed}' rimosso.")
        except (ValueError, IndexError):
            print("Indice non valido.")

def main():
    tasks = load_tasks()
    while True:
        print("\nOpzioni: [a]ggiungi, [v]edi, [r]imuovi, [e]sci")
        scelta = input("Seleziona un'opzione: ").strip().lower()
        if scelta == 'a':
            add_task(tasks)
        elif scelta == 'v':
            view_tasks(tasks)
        elif scelta == 'r':
            remove_task(tasks)
        elif scelta == 'e':
            print("Uscita dal programma. Arrivederci!")
            break
        else:
            print("Opzione non riconosciuta. Riprovare.")

if __name__ == "__main__":
    main()