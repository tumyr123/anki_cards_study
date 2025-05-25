import genanki

def createModul(modulId):
  EXISTING_DECK_ID = 2059400110  # тот же deck_id, что и раньше

  # Новый шаблон с новым model_id
  new_model = genanki.Model(
    1122334455,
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

def addCard(new_model):

  # Добавим карточки к новой модели
  note1 = genanki.Note(
    model=new_model,
    fields=["The only true wisdom is in knowing you know nothing.", "Socrates"]
  )

  note2 = genanki.Note(
    model=new_model,
    fields=["To be, or not to be, that is the question.", "Shakespeare"]
  )


def createFile(carts,deck):
  deck.add_note(carts[1])
  deck.add_note(carts[2])

  # Сохраняем в файл
  genanki.Package(deck).write_to_file('new_model_only.apkg')