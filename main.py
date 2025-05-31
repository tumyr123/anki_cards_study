from source.anki import createModul,createFile,addCard
from source.fromChat import File

modulId = 1122334455
sourceTXT = "source/chatgpt.txt"


data = File(sourceTXT)
data.readFile()
data.datafor_matrixData()
matrixData = data.get_matrixData()

for i in matrixData:
    pass

newModul,newDeck = createModul(modulId)
newCarts = addCard(newModul)
newFile = createFile(newCarts,newDeck)



