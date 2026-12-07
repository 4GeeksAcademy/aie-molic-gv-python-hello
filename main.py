import csv

# 1. Lista de tareas en memoria

tasks = []


# 2. Añadir una nueva tarea

def add_one_task(title):
    title = title.strip()

    if title:
        tasks.append(title)
    else:
        print("El título no puede estar vacío.")


# 3. Mostrar las tareas pendientes

def print_list():
    if not tasks:
        print("No hay tareas pendientes.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


# 4. Eliminar una tarea por su posición

def delete_task(number_to_delete):
    if 1 <= number_to_delete <= len(tasks):
        del tasks[number_to_delete - 1]
    else:
        print("La posición indicada no es válida.")


# 5. Guardar las tareas en un archivo CSV

def save_todos():
    with open("todos.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for task in tasks:
            writer.writerow([task])


# 6. Cargar las tareas desde un archivo CSV

def load_todos():
    try:
        with open("todos.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            tasks.clear()

            for row in reader:
                if row:
                    tasks.append(row[0])

        print("Tareas cargadas correctamente.")

    except FileNotFoundError:
        print("Todavía no existe un archivo de tareas guardadas.")


# 7. Mostrar el menú interactivo

def show_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Añadir tarea")
    print("2. Mostrar tareas")
    print("3. Eliminar tarea")
    print("4. Guardar tareas")
    print("5. Cargar tareas")
    print("6. Salir")


# 8. Ejecutar el menú principal

def main():
    load_todos()

    while True:
        show_menu()

        option = input("Selecciona una opción: ")

        if option == "1":
            title = input("Introduce una nueva tarea: ")
            add_one_task(title)

        elif option == "2":
            print_list()

        elif option == "3":
            try:
                number = int(input("Número de tarea a eliminar: "))
                delete_task(number)
            except ValueError:
                print("Debes introducir un número entero.")

        elif option == "4":
            save_todos()
            print("Tareas guardadas correctamente.")

        elif option == "5":
            load_todos()

        elif option == "6":
            save_todos()
            print("Tareas guardadas correctamente.")
            print("Hasta pronto.")
            break

        else:
            print("Opción no válida.")


# 9. Punto de entrada de la aplicación

if __name__ == "__main__":
    main()
