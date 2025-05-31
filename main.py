

from source.anki import createModul,createFile,addCard,MyAnky
from source.fromChat import File

modulId = 1122334455
sourceTXT = "source/chatgpt.txt"


data = File(sourceTXT)
data.readFile()
data.datafor_matrixData()
matrixData = data.get_matrixData()

MyModul = MyAnky(modulId)
MyModul.createModul()



for i in matrixData:
    word = i.word
    example = i.example
    translate = i.translate
    MyModul.addCard(word,example,translate)


MyModul.createFile()


#
# newModul,newDeck = createModul(modulId)
# newCarts = addCard(newModul)
# newFile = createFile(newCarts,newDeck)



