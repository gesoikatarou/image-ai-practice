import tkinter as tk
from tkinter import messagebox as tmsg
from tkinter import filedialog
from PIL import Image,ImageTk
from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

beforeimg = None

def ButtonClick():
    global beforeimg,picimg

    filename = filedialog.askopenfilename(filetypes=[("ビットマップ","*.bmp"),("JPEGファイル","*.jpg"),("スペース画像ファイル","*.bmp *.jpg"),("すべて","*.*")])
    if filename:
        if beforeimg is not None:
            canvas.delete(beforeimg)
    img = Image.open(filename)

    result = model.predict(source = img)
    resultdata = result[0].plot()
    resultrgb = cv2.cvtColor(resultdata,cv2.COLOR_BGR2RGB)
    resultimg = Image.fromarray(resultrgb)

    picimg = ImageTk.PhotoImage(image=resultimg)
    beforeimg = canvas.create_image(0,0,anchor=tk.NW,image=picimg)

root = tk.Tk()
root.geometry("1024x1024")

canvas = tk.Canvas(root,width=1024,height=768,bg="white")
canvas.place(x=0,y=0)

openbutton = tk.Button(root,text="開く",font=("helvetica",14),command=ButtonClick)
openbutton.place(x=30,y=900)

root.mainloop()

