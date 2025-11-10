import tkinter
import math

class Calculator(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calcultor")
        self.resizable(0,0)
        self.geometry("500x200")

        self.op=None
        self.first_number=0
        self.error=False

        self.create()
        self.locate()
    
    def show_number(self,num):
        self.monitor.config(state="normal")
        data=self.monitor.get()
        self.op_list=["+","-","*","\u00F7","^","log","comb","pre"]

        if data=="0" or data in self.op_list:
            self.monitor.delete(0,tkinter.END)
        self.monitor.insert(tkinter.END,num)
        self.monitor.config(state="disabled")
    
    def clear_one(self):
        self.enable()

        self.monitor.config(state="normal")
        data=self.monitor.get()
        if len(data)<=1 or data.replace(" ","").isalpha()==True:
            self.monitor.delete(0,tkinter.END)
            self.monitor.insert(0,"0")
        else:
            self.monitor.delete(len(data)-1,tkinter.END)
        self.monitor.config(state="disabled")

    def clear_all(self):
        self.enable()

        self.monitor.config(state="normal")
        self.monitor.delete(0,tkinter.END)
        self.monitor.insert(0,"0")
        self.op=None
        self.first_number=0
        self.monitor.config(state="disabled")

    def show_dot(self):

        self.monitor.config(state="normal")
        data=self.monitor.get()
        self.op_list=["+","-","*","\u00F7","^","log","comb","per"]
        if data=="" or data in self.op_list:
            self.monitor.delete(0,tkinter.END)
            self.monitor.insert(0,"0.")
        elif "." not in data and data.replace("-","").isdigit()==True:
            self.monitor.insert(tkinter.END,".")
        
        self.monitor.config(state="disabled")

    def btn_list(self):
        return[self.btn_0,self.btn_1,self.btn_2,self.btn_3,self.btn_4,self.btn_5,self.btn_6,self.btn_7,self.btn_8,self.btn_9,self.btn_plus,self.btn_min,self.btn_multi,self.btn_div,self.btn_sqrt,self.btn_pow,self.btn_dot,self.btn_cbrt,self.btn_comb,self.btn_prc,self.btn_factorail,self.btn_log,self.btn_per]
    
    def disable(self):
        btn=self.btn_list()

        for i in btn:
            i.config(state="disabled")

        self.error=True

    def enable(self):
        btn=self.btn_list()

        for i in btn:
            i.config(state="normal")

        self.error=False

    def show_error(self,msg):
        self.monitor.config(state="normal")
        self.monitor.delete(0,tkinter.END)
        self.monitor.insert(0,msg)
        self.monitor.config(state="disabled")
        self.disable()

    def show_sqrt(self):
        self.monitor.config(state="normal")
        if self.monitor.get().replace(".","").replace("-","").isdigit()==True:
            number=float(self.monitor.get())

            self.first_number=number
            self.op="\u221A"
            self.monitor.delete(0,tkinter.END)

            if number==int(number):
                self.monitor.insert(0,f"\u221A{int(number)}")
            else:
                self.monitor.insert(0,f"\u221A{number}")

            self.disable()
        self.monitor.config(state="disabled")

    def show_cbrt(self):
        self.monitor.config(state="normal")
        if self.monitor.get().replace(".","").replace("-","").isdigit()==True:
            number=float(self.monitor.get())

            self.first_number=number
            self.op="3\u221A"
            self.monitor.delete(0,tkinter.END)

            if number==int(number):
                self.monitor.insert(0,f"3\u221A{int(number)}")
            else:
                self.monitor.insert(0,f"3\u221A{number}")

            self.disable()
        self.monitor.config(state="disabled")
    
    def show_facto(self):
        self.monitor.config(state="normal")
        if self.monitor.get().replace(".","").replace("-","").isdigit()==True:
            number=float(self.monitor.get())
            if number<0 or number!=int(number):
                self.show_error("Invalid Input")
                return
            self.first_number=number
            self.op="!"
            self.monitor.delete(0,tkinter.END)
            self.monitor.insert(0,f"{int(number)}!")

            self.disable()

        self.monitor.config(state="disabled")

    def show_percrnt(self):
        self.monitor.config(state="normal")
        self.monitor.config(state="normal")
        if self.monitor.get().replace(".","").replace("-","").isdigit()==True:
            number=float(self.monitor.get())

            self.first_number=number
            self.op="%"
            self.monitor.delete(0,tkinter.END)
            if number == int(number):
                self.monitor.insert(0,f"{int(number)}%")
            else:
                self.monitor.insert(0,f"{number}%")

            self.disable()
        self.monitor.config(state="disabled")

    def show_op(self,op):
        self.monitor.config(state="normal")
        if self.monitor.get().replace(".","").replace("-","").isdigit()==True:
            self.first_number=float(self.monitor.get())
            self.op=op
            self.monitor.delete(0,tkinter.END)
            self.monitor.insert(0,op)

        self.monitor.config(state="disabled")

    def equal(self):
        self.monitor.config(state="normal")
        list_show=["\u221A","3\u221A","!","%"]
        if self.op in list_show:
            match self.op:
                case "\u221A":
                    if self.first_number>=0:
                        result=math.sqrt(self.first_number)
                    else:
                        self.show_error("Invalid Input")
                        return
                case "3\u221A":
                    if self.first_number>=0:
                        result=math.cbrt(self.first_number)
                    else:
                        self.show_error("Invalid Input")
                        return
                case "!":
                    if self.first_number<0 or self.first_number!=(self.first_number):
                        self.show_error("Invalid Input")
                    result=math.factorial(int(self.first_number))
                case "%":
                    result=self.first_number/100
            self.monitor.delete(0,tkinter.END)
            if result==int(result):
                self.monitor.insert(0,str(int(result)))
            else:
                self.monitor.insert(0,str(result))
            
            self.first_number=result
            self.op=None
            self.enable()
            self.monitor.config(state="disabled")
            return
        else:
            second_number=float(self.monitor.get())
            result=0
            match self.op:
                case "+":
                    result=self.first_number+second_number
                case "-":
                    result=self.first_number-second_number
                case "*":
                    result=self.first_number*second_number
                case "^":
                    result=self.first_number**second_number
                case "\u00F7":
                    if second_number==0:
                        self.show_error("can not divide by zero")
                        return
                    result=self.first_number/second_number
                case "log":
                    if self.first_number<=0 or second_number<=0:
                        self.show_error("invalid input")
                        return
                    if second_number==1:
                        self.show_error("invalid input")
                        return
                    result=math.log(self.first_number,second_number)

                case "comb":
                    if second_number<0 or self.first_number<0:
                        self.show_error("invalid input")
                        return
                    if second_number !=int(second_number) or self.first_number !=int(self.first_number):
                        self.show_error("invalid input")
                        return
                    if second_number> self.first_number:
                        self.show_error("invalid input")
                        return
                    n= int(self.first_number)
                    r= int(second_number)
                    result=math.comb(n,r)
                case "pre":
                    if second_number<0 or self.first_number<0:
                        self.show_error("invalid input")
                        return
                    if second_number !=int(second_number) or self.first_number !=int(self.first_number):
                        self.show_error("invalid input")
                        return
                    if second_number> self.first_number:
                        self.show_error("invalid input")
                        return
                    n= int(self.first_number)
                    r= int(second_number)
                    result=math.factorial(n)//math.factorial(n-r)
            self.monitor.delete(0,tkinter.END)
            if result==int(result):
                self.monitor.insert(0,str(int(result)))
            else:
                self.monitor.insert(0,str(result))

            self.first_number=result
            self.op=None
            self.monitor.config(state="disabled")
            return

    def create(self):
        num_bg="#00b4d8"
        num_abg="#0077b6"
        num_fg="#000"
        num_afg="#fff"

        op_bg="#fca311"
        op_abg="#fc8500"

        eq_bg="#e63946"
        eq_abg="#c1121f"

        font=("Arial",12)

        #Entry
        self.monitor=tkinter.Entry(self,state="normal",width=40,disabledforeground=num_fg,font=("Arial",16),border=5)
        self.monitor.insert(0,"0")
        self.monitor.config(state="disabled")

        #brn_number
        self.btn_0=tkinter.Button(self,text=0,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("0"))
        self.btn_1=tkinter.Button(self,text=1,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("1"))
        self.btn_2=tkinter.Button(self,text=2,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("2"))
        self.btn_3=tkinter.Button(self,text=3,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("3"))
        self.btn_4=tkinter.Button(self,text=4,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("4"))
        self.btn_5=tkinter.Button(self,text=5,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("5"))
        self.btn_6=tkinter.Button(self,text=6,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("6"))
        self.btn_7=tkinter.Button(self,text=7,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("7"))
        self.btn_8=tkinter.Button(self,text=8,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("8"))
        self.btn_9=tkinter.Button(self,text=9,font=font,bg=num_bg,cursor="hand2",activebackground=num_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_number("9"))
    
        #btn_op
        self.btn_plus=tkinter.Button(self,text="+",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("+"))
        self.btn_min=tkinter.Button(self,text="-",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("-"))
        self.btn_multi=tkinter.Button(self,text="*",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("*"))
        self.btn_div=tkinter.Button(self,text="\u00F7",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("\u00F7"))
        self.btn_pow=tkinter.Button(self,text="^",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("^"))
        self.btn_sqrt=tkinter.Button(self,text="\u221A",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command=self.show_sqrt)
        self.btn_cbrt=tkinter.Button(self,text="3\u221A",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command=self.show_cbrt)
        self.btn_factorail=tkinter.Button(self,text="!",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command=self.show_facto)
        self.btn_log=tkinter.Button(self,text="log",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("log"))
        self.btn_comb=tkinter.Button(self,text="comb",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("comb"))
        self.btn_per=tkinter.Button(self,text="per",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command= lambda: self.show_op("pre"))
        self.btn_prc=tkinter.Button(self,text="%",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command=self.show_percrnt)
        self.btn_dot=tkinter.Button(self,text=".",font=font,bg=op_bg,cursor="hand2",activebackground=op_abg,fg=num_fg,activeforeground=num_afg,padx=10,pady=5,command=self.show_dot)

        self.btn_eq=tkinter.Button(self,text="=",font=font,bg=eq_bg,cursor="hand2",activebackground=eq_abg,fg=num_bg,activeforeground=num_afg,padx=10,pady=5,command=self.equal)
        self.btn_clear=tkinter.Button(self,text="C",font=font,bg=eq_bg,cursor="hand2",activebackground=eq_abg,fg=num_bg,activeforeground=num_afg,padx=10,pady=5,command=self.clear_one)
        self.btn_clearall=tkinter.Button(self,text="CA",font=font,bg=eq_bg,cursor="hand2",activebackground=eq_abg,fg=num_bg,activeforeground=num_afg,padx=10,pady=5,command=self.clear_all)

    def locate(self):
        self.monitor.grid(row=0,column=0,columnspan=7,sticky="news")

        #brn_number
        self.btn_7.grid(row=1,column=0,sticky="we")
        self.btn_8.grid(row=1,column=1,sticky="we")
        self.btn_9.grid(row=1,column=2,sticky="we")

        self.btn_4.grid(row=2,column=0,sticky="we")
        self.btn_5.grid(row=2,column=1,sticky="we")
        self.btn_6.grid(row=2,column=2,sticky="we")

        self.btn_1.grid(row=3,column=0,sticky="we")
        self.btn_2.grid(row=3,column=1,sticky="we")
        self.btn_3.grid(row=3,column=2,sticky="we")

        self.btn_0.grid(row=4,column=1,sticky="we",columnspan=2)
    
        #btn_op
        self.btn_factorail.grid(row=1,column=3,sticky="we")
        self.btn_prc.grid(row=1,column=4,sticky="we")
        self.btn_clear.grid(row=1,column=5,sticky="we")
        self.btn_clearall.grid(row=1,column=6,sticky="we")

        self.btn_plus.grid(row=2,column=3,sticky="we")
        self.btn_min.grid(row=2,column=4,sticky="we")
        self.btn_log.grid(row=2,column=5,sticky="we")
        self.btn_cbrt.grid(row=2,column=6,sticky="we")

        self.btn_multi.grid(row=3,column=3,sticky="we")
        self.btn_div.grid(row=3,column=4,sticky="we")
        self.btn_comb.grid(row=3,column=5,sticky="we")
        self.btn_per.grid(row=3,column=6,sticky="we")

        self.btn_pow.grid(row=4,column=3,sticky="we")
        self.btn_sqrt.grid(row=4,column=4,sticky="we")
        self.btn_dot.grid(row=4,column=0,sticky="we")
        self.btn_eq.grid(row=4,column=5,columnspan=2,sticky="we")

    def show(self):
        self.mainloop()

test=Calculator()
test.show()