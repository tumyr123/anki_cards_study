from dataclasses import dataclass



def test():
    filename = "chatgpt.txt"
    matrix = readFile(filename)
    # print(matrix[6])
    # print("sdasd")
    matrixData = list()
    for i in range(0,len(matrix)-4,5):
        print(matrix[i])
        temp = dataclass()
        temp.word = matrix[i+1]
        temp.example = matrix[i+2]
        temp.translate = matrix[i+4]
        matrixData.append(temp)

    print(matrixData[2].word)
    print(matrixData[2].example)
    print(matrixData[2].translate)


def test_class():
    filename = "chatgpt.txt"
    TestFile = File(filename)
    TestFile.readFile()
    TestFile.datafor_matrixData_for3()
    matrixData = TestFile.get_matrixData()
    for i in matrixData:
        print("{},{},{}".format(i.word,i.example,i.translate))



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
        self.matrix = list() # здесь храним строки из chatgpt.txt в виде массива
        self.matrixData = list()  # здесь храним структуры в виде массива
        self.count = 0
        self.type_count = 0
    def readFile(self):
        with open(self.filename, 'r', encoding='UTF-8') as file:
            while line := file.readline():
                if not line or line == "\n" or line == "\\\n" or line == "//\n":
                    line = ""
                    pass
                elif line == "**\n":
                        self.count += 1
                        self.matrix.append(line.rstrip())
                else:
                    self.matrix.append(line.rstrip())


                ##print(line.rstrip())
        #self.count /= 2

    def datafor_matrixData_for3_old(self):
        #**
        #abstimmen mit + Dat
        #Ich habe den Zeitplan mit meinem Kollegen abgestimmt.
        #//
        #Я согласовал график со своим коллегой.
        for i in range(0, len(self.matrix) - 4, 5):
            temp = dataclass()
            temp.word =self.matrix[i + 1]
            temp.example = self.matrix[i + 2]
            temp.translate = self.matrix[i + 4]
            self.matrixData.append(temp)


    def get_type(self):
        return self.type_count

    def type_get(self):
        type_count = 0
        for i in range(len(self.matrix)):

            if self.matrix[i+1] == "**":
                break
            type_count += 1


        self.type_count = type_count
       # print(self.type_count)
    def datafor_matrisx_universal(self):
        self.type_get()
        if (self.type_count == 3):
            self.datafor_matrixData_for3()
        elif (self.type_count == 2):
            self.datafor_matrixData_for2()
        else:
            print("We have a trouble")

    def datafor_matrixData_for3(self):
        for i in range(0, len(self.matrix) - 3, 4):
            temp = dataclass()
            temp.word =self.matrix[i + 1]
            temp.example = self.matrix[i + 2]
            temp.translate = self.matrix[i + 3]
            self.matrixData.append(temp)



    def datafor_matrixData_for2(self):
        #**
        #Hola, ¿cómo estás?
        #Привет, как дела?
        #


        for i in range(0, len(self.matrix) - 2, 3):
            temp = dataclass()
            temp.word = "nofing"
            temp.example = self.matrix[i + 1]
            temp.translate = self.matrix[i + 2]
            self.matrixData.append(temp)

    def get_matrixData(self):
        return self.matrixData

    def get_matrix_original(self):
        return self.matrix
    def get_count(self):
        print(self.count)







def test_class_spanish():
    filename = "spanish.txt"
    TestFile = File(filename)
    TestFile.readFile()
    TestFile.datafor_matrixData_for3()
    matrixData = TestFile.get_matrixData()
    for i in matrixData:
        print("{},{}".format(i.example,i.translate))

def test_type_universal():
    filename = "spanish.txt"
    TestFile = File(filename)
    TestFile.readFile()
    TestFile.datafor_matrisx_universal()
    matrixData = TestFile.get_matrixData()
    for i in matrixData:
        print("{},{},{}".format(i.word,i.example,i.translate))
        #print(i.translate)


def test_writeMatrix():
    filename = "spanish.txt"
    TestFile = File(filename)
    TestFile.readFile()
    matrixData = TestFile.get_matrixData()
    print(matrixData)


def convertData():
    matrix = list()
    matrix.append([0,1,1])
    matrix.append([])
    print(matrix[0][1])


def test_matixRead():
    filename = "spanish.txt"
    TestFile = File(filename)
    TestFile.readFile()
    #matrix = TestFile.get_matrix_original()
    matrix = TestFile.get_matrixData()
    TestFile.get_count()
    for i in matrix:
        print(i)

if __name__ == "__main__":
    test_type_universal()
    # test_matixRead()
    #test_class()
   # test_class_spanish()
    # test()
    # convertData()

