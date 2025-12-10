from tkinter import *
import tkinter as tk

# ========== PHẦN a) Form thông tin cá nhân ==========
def create_personal_info_form():
    personal_window = Toplevel()
    personal_window.title("Thông tin cá nhân")
    personal_window.geometry("400x250")
    
    # Tiêu đề
    Label(personal_window, text="THÔNG TIN CÁ NHÂN", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
    
    # Các trường thông tin
    labels = ["Họ tên:", "Ngày tháng năm sinh:", "MSSV:", "Ngành học:"]
    entries = []
    
    for i, label_text in enumerate(labels):
        Label(personal_window, text=label_text, anchor="w").grid(row=i+1, column=0, sticky=W, padx=10, pady=5)
        entry = Entry(personal_window, width=30)
        entry.grid(row=i+1, column=1, padx=10, pady=5)
        entries.append(entry)
    
    # Nút hiển thị
    def show_info():
        info = f"Họ tên: {entries[0].get()}\nNgày sinh: {entries[1].get()}\nMSSV: {entries[2].get()}\nNgành học: {entries[3].get()}"
        result_label.config(text=info)
    
    Button(personal_window, text="Hiển thị thông tin", command=show_info).grid(row=5, column=0, columnspan=2, pady=10)
    
    # Label hiển thị kết quả
    result_label = Label(personal_window, text="", justify=LEFT, bg="white", relief="solid", width=40, height=4)
    result_label.grid(row=6, column=0, columnspan=2, padx=10, pady=5)

# ========== PHẦN b) Form radio button ==========
def create_radio_form():
    radio_window = Toplevel()
    radio_window.title("Radio Button Form")
    radio_window.geometry("300x200")
    
    # Tiêu đề
    Label(radio_window, text="Welcome", font=("Arial", 14, "bold")).pack(pady=10)
    
    # Tạo biến cho radio button
    var = IntVar()
    var.set(1)  # Mặc định chọn First
    
    # Tạo radio buttons
    radio_frame = Frame(radio_window)
    radio_frame.pack()
    
    Radiobutton(radio_frame, text="First", variable=var, value=1, font=("Arial", 11)).pack(anchor=W, padx=50, pady=3)
    Radiobutton(radio_frame, text="Second", variable=var, value=2, font=("Arial", 11)).pack(anchor=W, padx=50, pady=3)
    Radiobutton(radio_frame, text="Third", variable=var, value=3, font=("Arial", 11)).pack(anchor=W, padx=50, pady=3)
    
    # Label hiển thị kết quả
    result_label = Label(radio_window, text="", font=("Arial", 11))
    result_label.pack(pady=10)
    
    # Hàm xử lý khi bấm nút
    def show_selection():
        selected = var.get()
        if selected == 1:
            result_label.config(text="Bạn chọn: First (Số 1)")
        elif selected == 2:
            result_label.config(text="Bạn chọn: Second (Số 2)")
        elif selected == 3:
            result_label.config(text="Bạn chọn: Third (Số 3)")
    
    # Nút Click Me
    Button(radio_window, text="Click Me", command=show_selection, font=("Arial", 11), bg="lightblue", width=10).pack(pady=5)

# ========== MAIN WINDOW ==========
root = Tk()
root.title("Bài 8 - Tkinter Forms")
root.geometry("300x150")

Label(root, text="CHỌN FORM CẦN MỞ", font=("Arial", 12, "bold")).pack(pady=10)

Button(root, text="Form thông tin cá nhân", command=create_personal_info_form, width=25, height=2).pack(pady=5)
Button(root, text="Form Radio Button", command=create_radio_form, width=25, height=2).pack(pady=5)

root.mainloop()