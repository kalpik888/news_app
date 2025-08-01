import requests
from tkinter import *
import io
import webbrowser
from urllib.request import urlopen
from PIL import Image,ImageTk

class News:
    def __init__(self):
        self.data = requests.get('https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=c02498eca45e4154a1f73c7b7efe3337').json()
        
        self.load_gui()
        self.load_news(0)

    def load_gui(self):
        self.root = Tk()
        self.root.geometry('350x600')
        self.root.resizable(0,0)
        self.root.title('magic news')
        self.root.configure(background='black')

    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()

    def load_news(self,index):
        self.clear()

        try:
            img_url = self.data['articles'][index]['urlToImage']
            raw = urlopen(img_url).read()
            im = Image.open(io.BytesIO(raw)).resize((350,250))
            photo = ImageTk.PhotoImage(im)
        except:
            img_url = 'https://www.hhireb.com/wp-content/uploads/2019/08/default-no-img.jpg'
            raw = urlopen(img_url).read()
            im = Image.open(io.BytesIO(raw)).resize((350, 250))
            photo = ImageTk.PhotoImage(im)

        label = Label(self.root,image=photo)
        label.pack()

        heading = Label(self.root,text=self.data['articles'][index]['title'],background='black',fg='white',wraplength=350,justify='center')
        heading.pack(pady=(10,20))
        heading.config(font=('verdana',15))

        details = Label(self.root,text=self.data['articles'][index]['description'],background='black',fg='white',wraplength=350,justify='center')
        details.pack(pady=(2,20))
        details.config(font=('verdana',12))

        frame = Frame(self.root,bg='black')
        frame.pack(expand=True,fill=BOTH)

        prev=Button(frame,text='Prev',width=16,height=3,command=lambda :self.load_news((index-1 + len(self.data)%len(self.data))))
        prev.pack(side=LEFT)

        read = Button(frame,text='Read More',width=16,height=3,command=lambda :self.open_link(self.data['articles'][index]['url']))
        read.pack(side=LEFT)

        next=Button(frame,text='Next',width=16,height=3,command=lambda :self.load_news((index+1)%len(self.data)))
        next.pack(side=LEFT)

        self.root.mainloop()

    def open_link(self,url):
        webbrowser.open(url)


obj = News()  
