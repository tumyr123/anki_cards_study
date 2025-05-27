from dataclasses import dataclass
from glob import translate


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


@dataclass()
class Data:
    word: str
    example: str
    translate: str


class File:
    def __init__(self,filename):
        self.filename = filename
        self.matrix = list()
        self.matrixData = list()
        self.count = 0
    def readFile(self):
        with open(self.filename, 'r', encoding='UTF-8') as file:
            while line := file.readline():
                self.matrix.append(line.rstrip())
                if line.rstrip() == "**":
                    self.count += 1
                ##print(line.rstrip())
        self.count /= 2
    def get_matrixData(self):

        for i in range(len(self.matrix)):




def convertData():
    matrix = list()
    matrix.append([0,1,1])
    matrix.append([])
    print(matrix[0][1])

if __name__ == "__main__":
    pass
    # test()
    # convertData()

