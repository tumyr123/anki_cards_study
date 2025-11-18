

from source.anki import createModul,createFile,addCard,MyAnky
from source.fromChat import File


def create_card_for3():
    modulId = 1122334455
    sourceTXT = "source/chatgpt.txt"

    data = File(sourceTXT)
    data.readFile()
    data.datafor_matrixData_for3()
    matrixData = data.get_matrixData()

    MyModul = MyAnky(modulId)
    MyModul.createModul()

    for i in matrixData:
        word = i.word
        example = i.example
        translate = i.translate
        MyModul.addCard_for3(word, example, translate)

    MyModul.createFile()

def create_card_for2():
    modulId = 1122334455
    sourceTXT = "source/spanish.txt"

    data = File(sourceTXT)
    data.readFile()
    data.datafor_matrixData_for2()
    matrixData = data.get_matrixData()

    MyModul = MyAnky(modulId)
    MyModul.createModul()

    for i in matrixData:
        word = i.word
        example = i.example
        translate = i.translate
        MyModul.addCard_for2(example, translate)

    MyModul.createFile()


def create_universal():
    modulId = 1122334455
    sourceTXT = "source/universal.txt"

    data = File(sourceTXT)
    data.readFile()

    MyModul = MyAnky(modulId)
    MyModul.createModul()


    data.datafor_matrisx_universal()

    matrixData = data.get_matrixData()
    type = data.get_type()
    print(type)
    MyModul.universal_add(matrixData,type)

    MyModul.createFile()

if __name__ == "__main__":
    #create_card_for2()
   # create_card_for3()
    create_universal()



#
# newModul,newDeck = createModul(modulId)
# newCarts = addCard(newModul)
# newFile = createFile(newCarts,newDeck)



