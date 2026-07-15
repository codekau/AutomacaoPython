def ler_links():
    with open("numeros.txt", "r") as arquivo:
        return arquivo.read().splitlines()

links = ler_links()

for link in links:
    print(link)