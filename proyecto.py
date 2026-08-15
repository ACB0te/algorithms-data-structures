from data_structures.RedBlackTree import *
from data_structures.BinaryTree import *
import random
import sys

sys.setrecursionlimit(1000000000)       # So the recursion does not give an error

def main():
    arbol = {}
    print("1. orden por defecto")
    print("2. orden aleatorio")
    opcion = -1
    while opcion != 1 and opcion !=2:
        try:
            opcion = int(input("Seleccione una opción: "))
        except:
            print("Seleccione un número")

    for i in range(3):

        letra = input("Introduce una letra: ")
        if opcion == 1:
            binary_tree, RB_tree = crear_arbol(letra.lower())
        else:
            binary_tree, RB_tree = crear_arbol_aleatorio(letra.lower())
        arbol[letra] = (binary_tree, RB_tree)

    for letra in arbol.keys() :
        for num,tree in enumerate(arbol[letra]):
            if num == 0:
                print("╔" + "═" * 38 + "╗")
                print("║" + "    BINARY TREE SUMMARY".center(30) + "        ║")
                print("╚" + "═" * 38 + "╝\n")
            else:
                print("╔" + "═" * 38 + "╗")
                print("║" + "    RED BLACK TREE SUMMARY".center(30) + "        ║")
                print("╚" + "═" * 38 + "╝\n")

            r = tree.root

            if r is None:
                print("║" + " <empty tree>".center(3) + "║")
            else:
                # 1. Root
                label = "Root:"
                print(r)
                value = r.data
                print(f" {label.ljust(15)} {str(value).rjust(21)} ")

                # 2. Left child
                label = "Left child:"
                if r.get_left():
                    value = r.get_left().data
                else:
                    value = "None"
                print(f" {label.ljust(15)}{str(value).rjust(21)} ")

                # 3. Right child
                label = "Right child:"
                if r.get_right():
                    value = r.get_right().data
                else:
                    value = "None"
                print(f" {label.ljust(15)}{str(value).rjust(21)} ")

                # 4. Total nodes
                label = "Total nodes:"
                value = tree.count_nodes_tree()
                print(f" {label.ljust(15)}{str(value).rjust(21)} ")

                # 5. Is balanced?
                label = "Is balanced?"
                value = tree.is_balanced_tree()
                print(f" {label.ljust(15)}{str(value).rjust(21)} ")

                # 6. Height
                label = "Height:"
                value = tree.height()
                print(f" {label.ljust(15)}{str(value).rjust(21)} ")

                # 7. Avg leaf depth
                label = "Avg leaf depth:"
                value = f"{tree.average_depth():.2f}"
                print(f" {label.ljust(15)}{value.rjust(21)} ")

                # 8. Longest path
                label = "Longest path:"
                path = tree.longest_path()
                print(f" {label.ljust(15)}",end=" ")
                for element in path:
                    print(element,end="->")
                print()


def crear_arbol(letra:str) -> list:
    RB_tree = RedBlackTree()
    Bin_tree = BinaryTree()
    with open("palabras_RAE_cleaned_noaccents.txt", "r") as fichero:
        for i, linea in enumerate(fichero):
            linea = linea.strip()
            if linea[0] == letra:
                RB_tree.insert(i, linea)
                Bin_tree.insert(i,linea)
    return Bin_tree,RB_tree

def crear_arbol_aleatorio(palabra:str):
    first_letter = palabra[0].lower()
    lista_ordenada = []
    with open("palabras_RAE_cleaned_noaccents.txt", "r") as fichero:
        for i, linea in enumerate(fichero):
            linea = linea.strip()
            if linea[0] == first_letter:
                lista_ordenada.append(linea)

    lista_desordenada = mezclar_lista(lista_ordenada)

    RB_tree = RedBlackTree()
    Bin_tree = BinaryTree()
    for i, palabra in enumerate(lista_desordenada):
            RB_tree.insert(i, palabra)
            Bin_tree.insert(i, palabra)
    return Bin_tree, RB_tree

def mezclar_lista(lista):
    lista_copiada = lista.copy()  # Para no modificar la original
    random.shuffle(lista_copiada)
    return lista_copiada


if __name__ == "__main__":
    main()
