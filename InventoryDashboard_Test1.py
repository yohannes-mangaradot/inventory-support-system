from tkinter import *  # to import all classes and modules

wind = Tk()  # define the object of Tk class
wind.title('Inventory Dashboard')
wind.geometry('1270x668+0+0')  # the windows will appear from top left corner
wind.resizable(0, 0)
wind.config(bg='white')

bg_image = PhotoImage(file='inventory.png')
titleLabel = Label(wind, image=bg_image, compound=LEFT, text=' Inventory Management System',
                   font=('times new roman', 40, 'bold'), bg='#3E5369', fg='white', anchor='w',
                   padx=20)  # to make text or label in windows that we made
titleLabel.place(x=0, y=0, relwidth=1)  # relwidth make it to the center top

logoutButton = Button(wind, text='Logout', font=('times new roman', 20, 'bold'), fg='#010c48')
logoutButton.place(x=1100, y=10)

subtitleLabel = Label(wind, text='Welcome Admin\t\t Date: 2026-12-5\t\t Time:11:47:56 am', font=('times new roman', 15),
                      bg='#4d636d', fg='white')
subtitleLabel.place(x=0, y=70, relwidth=1)

leftFrame = Frame(wind)
leftFrame.place(x=0, y=102, width=200, height=555)

logo_image = PhotoImage(file='checklist.png')
imageLabel = Label(leftFrame, image=logo_image)
imageLabel.pack()

menuLabel = Label(leftFrame, text='Menu', font=('times new roman', 20), bg='#009687')
menuLabel.pack(fill=X)

employee_icon = PhotoImage(file='employee.png')
employee_button = Button(leftFrame, image=employee_icon, compound=LEFT, text=' Employee',
                         font=('times new roman', 20, 'bold'), anchor='w')
employee_button.pack(fill=X)

supplier_icon = PhotoImage(file='supplier.png')
supplier_button = Button(leftFrame, image=supplier_icon, compound=LEFT, text=' Supplier',
                         font=('times new roman', 20, 'bold'), anchor='w')
supplier_button.pack(fill=X)

category_icon = PhotoImage(file='category.png')
category_button = Button(leftFrame, image=category_icon, compound=LEFT, text=' Category',
                         font=('times new roman', 20, 'bold'), anchor='w')
category_button.pack(fill=X)

product_icon = PhotoImage(file='product.png')
product_button = Button(leftFrame, image=product_icon, compound=LEFT, text=' Product',
                        font=('times new roman', 20, 'bold'), anchor='w')
product_button.pack(fill=X)

sales_icon = PhotoImage(file='sales.png')
sales_button = Button(leftFrame, image=sales_icon, compound=LEFT, text=' Sales', font=('times new roman', 20, 'bold'),
                      anchor='w')
sales_button.pack(fill=X)

exit_icon = PhotoImage(file='logout.png')
exit_button = Button(leftFrame, image=exit_icon, compound=LEFT, text=' Exit', font=('times new roman', 20, 'bold'),
                     anchor='w')
exit_button.pack(fill=X)

emp_frame = Frame(wind, bg='#2C3E50', bd=3, relief=RIDGE)
emp_frame.place(x=400, y=125, height=170, width=280)
total_emp_icon = PhotoImage(file='total_emp.png')
total_emp_icon_label = Label(emp_frame, image=total_emp_icon, bg='#2C3E50')
total_emp_icon_label.pack()

total_emp_label = Label(emp_frame, text='Total Employee', bg='#2C3E50', fg='white',
                        font=('times new roman', 15, 'bold'))
total_emp_label.pack()

total_emp_count_label = Label(emp_frame, text='800', bg='#2C3E50', fg='white', font=('times new roman', 20, 'bold'))
total_emp_count_label.pack()

sup_frame = Frame(wind, bg='#F2A61E', bd=3, relief=RIDGE)
sup_frame.place(x=800, y=125, height=170, width=280)
total_sup_icon = PhotoImage(file='total_sup.png')
total_sup_icon_label = Label(sup_frame, image=total_sup_icon, bg='#F2A61E')
total_sup_icon_label.pack()

total_sup_label = Label(sup_frame, text='Total Supplier', bg='#F2A61E', fg='white',
                        font=('times new roman', 15, 'bold'))
total_sup_label.pack()

total_sup_count_label = Label(sup_frame, text='800', bg='#F2A61E', fg='white', font=('times new roman', 20, 'bold'))
total_sup_count_label.pack()

cat_frame = Frame(wind, bg='#C0D9CB', bd=3, relief=RIDGE)
cat_frame.place(x=400, y=310, height=170, width=280)
total_cat_icon = PhotoImage(file='total_cat.png')
total_cat_icon_label = Label(cat_frame, image=total_cat_icon, bg='#C0D9CB')
total_cat_icon_label.pack()

total_cat_label = Label(cat_frame, text='Total Category', bg='#C0D9CB', fg='white',
                        font=('times new roman', 15, 'bold'))
total_cat_label.pack()

total_cat_count_label = Label(cat_frame, text='800', bg='#C0D9CB', fg='white', font=('times new roman', 20, 'bold'))
total_cat_count_label.pack()

prod_frame = Frame(wind, bg='#D85935', bd=3, relief=RIDGE)
prod_frame.place(x=800, y=310, height=170, width=280)
total_prod_icon = PhotoImage(file='total_prod.png')
total_prod_icon_label = Label(prod_frame, image=total_prod_icon, bg='#D85935')
total_prod_icon_label.pack()

total_prod_label = Label(prod_frame, text='Total Product', bg='#D85935', fg='white',
                         font=('times new roman', 15, 'bold'))
total_prod_label.pack()

total_prod_count_label = Label(prod_frame, text='800', bg='#D85935', fg='white', font=('times new roman', 20, 'bold'))
total_prod_count_label.pack()

sal_frame = Frame(wind, bg='#B0C0CD', bd=3, relief=RIDGE)
sal_frame.place(x=600, y=495, height=170, width=280)
total_sal_icon = PhotoImage(file='total_sales.png')
total_sal_icon_label = Label(sal_frame, image=total_sal_icon, bg='#B0C0CD')
total_sal_icon_label.pack()

total_sal_label = Label(sal_frame, text='Total Sales', bg='#B0C0CD', fg='white', font=('times new roman', 15, 'bold'))
total_sal_label.pack()

total_sal_count_label = Label(sal_frame, text='800', bg='#B0C0CD', fg='white', font=('times new roman', 20, 'bold'))
total_sal_count_label.pack()

wind.mainloop()  # all the code will be inside mainloop only
