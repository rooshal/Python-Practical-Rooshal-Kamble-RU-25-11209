# Unit 3 - Q3.3: Basic library management
class Book:
    def __init__(self,isbn,title,author):
        self.isbn,self.title,self.author=isbn,title,author; self.available=True
class Member:
    def __init__(self,member_id,name):
        self.member_id,self.name=member_id,name; self.borrowed=[]
class Library:
    def __init__(self): self.books={}
    def add(self,book): self.books[book.isbn]=book
    def search(self,word):
        return [b for b in self.books.values() if word.lower() in (b.title+" "+b.author).lower()]
    def issue(self,isbn,member):
        b=self.books[isbn]
        if not b.available: raise ValueError("Book already issued")
        if len(member.borrowed)>=3: raise ValueError("Borrowing limit reached")
        b.available=False; member.borrowed.append(isbn); print("Issued:",b.title)
    def return_book(self,isbn,member):
        if isbn not in member.borrowed: raise ValueError("Not borrowed by this member")
        member.borrowed.remove(isbn); self.books[isbn].available=True; print("Returned.")
lib=Library()
for row in [("101","Python Basics","A Author"),("102","Data Structures","B Writer"),("103","Learning OOP","C Teacher")]:
    lib.add(Book(*row))
user=Member("M01","Student")
while True:
    print("1 Search 2 List 3 Issue 4 Return 0 Exit")
    c=input("Choice: ")
    try:
        if c=="0": break
        if c=="1":
            for b in lib.search(input("Keyword: ")): print(b.isbn,b.title,b.author,b.available)
        elif c=="2":
            for b in lib.books.values(): print(b.isbn,b.title,"Available:",b.available)
        elif c=="3": lib.issue(input("ISBN: "),user)
        elif c=="4": lib.return_book(input("ISBN: "),user)
        else: print("Invalid choice")
    except (KeyError,ValueError) as e: print("Error:",e)
