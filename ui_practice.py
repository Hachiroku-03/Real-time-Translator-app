import tkinter as tk
from deep_translator import GoogleTranslator 

# def change_text():
#     my_label.config(text="You clicked the button 🎉", fg="blue")

# root = tk.Tk()
# root.title("My First UI")
# root.geometry("400x300")


# my_label = tk.Label(root, text="Waiting for click.....", font=("san-serif",50))
# my_label.pack(pady=20)

# my_button = tk.Button(root, text="click me", font=("Arial", 16), command= change_text)
# my_button.pack()

# root.mainloop()

# num = 0

# def numeber_counter():
#     global num

#     num += 1

#     # my_label = tk.Label(root, text=new_num, font=("Arial",16))
#     my_label.config(text=num)

# root = tk.Tk()
# root.title("My num counter")
# root.geometry("400x300")

# my_label = tk.Label(root, text="0", font=("Arial", 16))
# my_label.pack(pady=20)

# my_button = tk.Button(root, text="Click me", font=("san-sarif", 16), command=numeber_counter)
# my_button.pack()

# root.mainloop()

         
        
def Greetings():
    user_name =  my_entry.get()
    lang = selected_language.get()

    if lang == "Spanish":
        # my_label.config(text=f"Hola,{user_name}")
        target_code = "es"
    elif lang == "Japanese":
        target_code = "ja"
        # my_label.config(text=f"Konnichiwa,{user_name}")
    elif lang == "Korean":
        target_code = "ko"
        # my_label.config(text=f"annyeonghaseyo,{user_name}")
    else:
        print(f"Hello,{user_name}")

    translator = GoogleTranslator(source="en", target=target_code).translate("Hello")

    my_label.config(text=f"{translator}, {user_name}")

root = tk.Tk()
root.title("My First Entry")
root.geometry("400x300")

my_entry = tk.Entry(root, font=("Arial",16))
my_entry.pack()

selected_language = tk.StringVar()
selected_language.set("Spanish")

dropdown = tk.OptionMenu(root, selected_language, "Spanish","Japanese","Korean")
dropdown.pack()

my_button = tk.Button(root, text="Greet me", font=("Ariel", 16),command=Greetings)
my_button.pack()

my_label = tk.Label(root)
my_label.pack()


root.mainloop()



# root = tk.Tk()
# root.geometry("400x300")

# selected_language = tk.StringVar()
# selected_language.set("Spanish")

# dropdown = tk.OptionMenu(root, selected_language, "Spanish","Japanese","Korean")
# dropdown.pack(pady=20)

# def show_choice():
#     choice = selected_language.get()
#     print(choice)

# button = tk.Button(root,text="Select language",command=show_choice)
# button.pack()

# root.mainloop()