import random

def generate_random_word(length=4):
    word = ""
    for _ in range(length):
        random_ascii = random.randint(ord('a'), ord('z'))
        word += chr(random_ascii)
    return word

def has_vowel(word):
    vowels = "aeiou"
    for char in word:
        if char in vowels:
            return True
    return False

def count_vowels_divide_conquer(matrix, r1, r2, c1, c2):
    
    if r1 == r2 and c1 == c2:
        word = matrix[r1][c1]
        return 1 if has_vowel(word) else 0

    rmid = (r1 + r2) // 2
    cmid = (c1 + c2) // 2

    count1 = count_vowels_divide_conquer(matrix, r1, rmid, c1, cmid)
    count2 = count_vowels_divide_conquer(matrix, r1, rmid, cmid + 1, c2)
    count3 = count_vowels_divide_conquer(matrix, rmid + 1, r2, c1, cmid)
    count4 = count_vowels_divide_conquer(matrix, rmid + 1, r2, cmid + 1, c2)

    return count1 + count2 + count3 + count4

def main():
    try:
        n = int(input("Tamaño de la matriz (N): "))
        if n <= 0:
            print("Debe ser un número positivo.")
            return

        print(f"\nGenerando matriz {n}x{n}...")
        matrix = []
        for _ in range(n):
            row = [generate_random_word() for _ in range(n)]
            matrix.append(row)

        print("\n--- Matriz ---")
        for row in matrix:
            print("  ".join(row))
        print("--------------\n")

        total_count = count_vowels_divide_conquer(matrix, 0, n - 1, 0, n - 1)

        print(f"Resultado: {total_count} palabras con vocal.")

    except ValueError:
        print("Error: Ingrese un entero.")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
