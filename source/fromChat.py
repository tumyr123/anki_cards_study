def test():
    filename = "chatgpt.txt"
    matrix = readFile(filename)
    print(matrix[6])
    print("sdasd")



def readFile(filename):
    matrix = list()
    with open(filename, 'r', encoding='UTF-8') as file:
        while line := file.readline():
            matrix.append(line.rstrip())
            ##print(line.rstrip())
    return matrix




if __name__ == "__main__":
    test()



