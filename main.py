from source.anki import createModul,createFile,addCard

modulId = 1122334455

newModul,newDeck = createModul(modulId)
newCarts = addCard(newModul)
newFile = createFile(newCarts,newDeck)

