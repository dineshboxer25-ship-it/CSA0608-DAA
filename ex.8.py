# Tower of Hanoi

def tower(n, source, auxiliary, destination):
    if n == 1:
        print(source, "->", destination)
        return

    tower(n-1, source, destination, auxiliary)
    print(source, "->", destination)
    tower(n-1, auxiliary, source, destination)

tower(3, 'A', 'B', 'C')
