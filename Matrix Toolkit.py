import numpy as np

def read_matrix(name):
    r = int(input("Enter rows of " + name + ": "))
    c = int(input("Enter columns of " + name + ": "))

    print("Enter matrix values:")
    data = []

    for i in range(r):
        row = list(map(float, input().split()))
        data.append(row)

    M = np.array(data)

    if M.shape != (r, c):
        raise ValueError("Invalid matrix values")

    return M


def main():

    while True:

        print("\n--- Matrix Toolkit ---")
        print("1. Addition")
        print("2. Multiplication")
        print("3. Transpose")
        print("4. Determinant")
        print("5. Inverse")
        print("6. Rank")
        print("7. Eigenvalues")
        print("8. Solve Ax = b")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "0":
            print("Program ended")
            break

        try:

            if choice == "1":
                A = read_matrix("A")
                B = read_matrix("B")
                print("Addition:\n", A + B)

            elif choice == "2":
                A = read_matrix("A")
                B = read_matrix("B")
                print("Multiplication:\n", A @ B)

            elif choice == "3":
                A = read_matrix("A")
                print("Transpose:\n", A.T)

            elif choice == "4":
                A = read_matrix("A")
                if A.shape[0] == A.shape[1]:
                    print("Determinant:", np.linalg.det(A))
                else:
                    print("Matrix must be square")

            elif choice == "5":
                A = read_matrix("A")
                if A.shape[0] == A.shape[1]:
                    if np.linalg.det(A) != 0:
                        print("Inverse:\n", np.linalg.inv(A))
                    else:
                        print("Inverse does not exist")
                else:
                    print("Matrix must be square")

            elif choice == "6":
                A = read_matrix("A")
                print("Rank:", np.linalg.matrix_rank(A))

            elif choice == "7":
                A = read_matrix("A")
                if A.shape[0] == A.shape[1]:
                    print("Eigenvalues:", np.linalg.eigvals(A))
                else:
                    print("Matrix must be square")

            elif choice == "8":
                A = read_matrix("A")
                b = np.array(list(map(float, input("Enter b values: ").split())))
                print("Solution:", np.linalg.solve(A, b))

            else:
                print("Invalid choice")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
