import genanki

def createModul(modulId):
  EXISTING_DECK_ID = 2059400110  # тот же deck_id, что и раньше

  # Новый шаблон с новым model_id
  new_model = genanki.Model(
    modulId,
    'New Model for Quotes',
    fields=[{'name': 'Quote'}, {'name': 'Author'}],
    templates=[{
      'name': 'Quote Card',
      'qfmt': '<i>{{Quote}}</i>',
      'afmt': '<i>{{Quote}}</i><br><br><b>{{Author}}</b>',
    }]
  )

  # Создаём новую "часть" существующей колоды
  partial_deck = genanki.Deck(
    EXISTING_DECK_ID,
    ''  # Название можно оставить пустым — Anki его не переопределит
  )

  return new_model,partial_deck

def addCard(new_model):

  cards = list()

  # Добавим карточки к новой модели
  note1 = genanki.Note(
    model=new_model,
    fields=["The only true wisdom is in knowing you know nothing.<br><br>"
            "sdsdsdsdsddsssdsd",
            "Socrates"]
  )

  note2 = genanki.Note(
    model=new_model,
    fields=["To be, or not to be, that is the question.", "Shakespeare"]
  )

  cards.append(note1)
  cards.append(note2)

  return cards


def createFile(cards,deck):
  deck.add_note(cards[0])
  deck.add_note(cards[1])

  # Сохраняем в файл
  genanki.Package(deck).write_to_file('new_model_only.apkg')



class MyAnky:
  def __init__(self,modulId):
    self.modulId = modulId

  def createModul(self):
    EXISTING_DECK_ID = 2059400110  # тот же deck_id, что и раньше

    # Новый шаблон с новым model_id
    self.new_model = genanki.Model(
      self.modulId,
      'New Model for Quotes',
      fields=[{'name': 'Quote'}, {'name': 'Author'}],
      templates=[{
        'name': 'Quote Card',
        'qfmt': '<i>{{Quote}}</i>',
        'afmt': '<i>{{Quote}}</i><br><br><b>{{Author}}</b>',
      }]
    )

    # Создаём новую "часть" существующей колоды
    self.partial_deck = genanki.Deck(
      EXISTING_DECK_ID,
      ''  # Название можно оставить пустым — Anki его не переопределит
    )




def test_class():
  modulId = 1122334455
  TestAnki = MyAnky(modulId)
  TestAnki.createModul()



if __name__ == "__main__":
  test_class()
