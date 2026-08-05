from flask import Flask,jsonify 

app = Flask(__name__)

class Book:
  def __init__(self,id,title):
    self.id = id
    self.title = title
  def to_dict(self):
    return{
      "id":self.id,
      "title":self.title
    }
class Author:
  def __init__(self,id,name,books):
    self.id = id
    self.name = name
    self.books = books

  def to_dict(self):
    return{
      'id':self.id,
      'name':self.name,
      'books':[book.to_dict() for book in self.books]
    }

authors = [
   Author(1,'Cosmas waweru',[
     Book(1,'kindred'),
     Book(2,'parable of the sower')
   ]),
    Author(2, "Toni Morrison", [
    Book(3, "Beloved"),
    Book(4, "Song of Solomon")
    ])

 ] 

@app.route('/authors')
def get_authors():
  return jsonify([author.to_dict() for author in authors])

@app.route('/authors/<int:id>')
def get_author(id):
  author = next((a for a in authors if a.id == id),None)
  return jsonify(author.to_dict() if author else("Author not found",404))

@app.route('/authors/<int:authors_id>/books/<int:book_id>')
def get_book_by_author(authors_id,book_id):
  author = next((a for a in authors if a.id == authors_id),None)
  if not author:
    return ('Author not found',404)
  book = next((b for b in author.books if b.id ==book_id),None)
  return jsonify(book.to_dict()) if book else ('Book not found',404)