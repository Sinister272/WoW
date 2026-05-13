from PySide6.QtWidgets import (QWidget, QApplication, QLabel, QVBoxLayout, QLineEdit,
                               QHBoxLayout, QPushButton, 
                               QFormLayout, QMessageBox,
                               QGraphicsView, QGraphicsScene, QGraphicsPixmapItem,
                               QTableWidget, QTableWidgetItem, QSpacerItem)
from PySide6.QtGui import QPixmap, QFont
import random
import os
import time
from PySide6.QtCore import Qt, QSize, QTimer
import pandas
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

app = QApplication()

class wow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Boosters Share")
        self.setMinimumSize(1000,800)
        self.setWindowIcon(QPixmap('Utils/midnight.png'))
        self.setStyleSheet(""" 
                           QWidget{background: black; Color: White}
                           QLineEdit {background: #313030 ;border-radius: 10px}
                           QTableWidget {background: rgba(255, 255, 255, 0.423)}
                           QHeaderView::Section {background: black}
        """)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        mlayout = QHBoxLayout()
        vlayout1 = QVBoxLayout()
        vlayout1.addSpacerItem(QSpacerItem(30,30))
        vlayout2 = QVBoxLayout()
        form = QFormLayout()
        form.setHorizontalSpacing(20)
        layout0 = QHBoxLayout()
        layout00 = QHBoxLayout()
        layout1 = QHBoxLayout()
        p1 = QPushButton()
        layout2 = QHBoxLayout()
        self.input1 = QLineEdit()
        self.input1.setFixedSize(200,20)
        self.input2 = QLineEdit()
        self.input2.setFixedSize(200,20)
        self.input3 = QLineEdit()
        self.input3.setFixedSize(200,20)
        self.input4 = QLineEdit()
        self.input4.setFixedSize(200,20)
        self.input5 = QLineEdit()
        self.input5.setFixedSize(200,20)
        exit_button = QPushButton()
        exit_button.setIcon(QPixmap('Utils/Cross.png'))
        exit_button.setIconSize(QSize(30,30))
        exit_button.setFixedSize(QSize(30,30))
        minimize_button = QPushButton()
        minimize_button.setIcon(QPixmap('Utils/minimize.png'))
        minimize_button.setIconSize(QSize(30,30))
        minimize_button.setFixedSize(QSize(30,30))
        self.b1 = QPushButton('Calculate')
        self.b1.setStyleSheet("background: blue; padding: 10px; border-radius: 15px")
        self.b1.setFixedSize(490,40)
        self.result_label = QLabel('0')
        self.result_label.setFont(QFont('Arial', 25))
        
        
        self.result_percent = QLabel('%')
        self.result_percent.setFont(QFont('Arial', 25))
        
        self.clock_scene = QGraphicsScene()
        self.clock_view = QGraphicsView(self.clock_scene)
        self.clock_view.setFixedSize(90,90)
        clock_circle = QGraphicsPixmapItem(QPixmap('Utils/Circle.jpg'))
        clock_circle.setScale(0.25)
        self.clock_hand = QGraphicsPixmapItem(QPixmap('Utils/Arrow.png'))
        self.clock_hand.setTransformOriginPoint(self.clock_hand.boundingRect().width()/2, 0)
        self.clock_hand.setScale(0.02)
        self.clock_hand.setPos(-584,44)
        
        self.timer_clock = QTimer()
        self.clock_view.setScene(self.clock_scene)
        self.clock_scene.addItem(clock_circle)
        self.clock_scene.addItem(self.clock_hand)

        self.pic_label = QLabel()
        self.pic_label.setFixedSize(600,750)
        self.pic_label.setPixmap(QPixmap('Utils/9946a4119.jpg'))
        
        form.addRow("Total Price", self.input1)
        form.addRow("How Much a $ Cost?", self.input2)
        form.addRow("Amount Given To Boosters (T)", self.input3)
        form.addRow("How Much Both Stake Holders Participated In Runs.", self.input4)
        form.addRow("How Much The Absent Stake Holder Participated.", self.input5)
        
        # datas + table
        self.table = QTableWidget(3,2)
        self.table.setFixedSize(494,110)
        self.table.setColumnWidth(0,240)
        self.table.setColumnWidth(1,240)
        self.table.setRowHeight(0,27)
        self.table.setRowHeight(1,27)
        self.table.setRowHeight(2,27)
        number_header = QTableWidgetItem('Payment No.')
        number_header.setTextAlignment(Qt.AlignmentFlag.AlignLeft)
        self.table.setVerticalHeaderLabels('...')
        self.table.setHorizontalHeaderItem(0,number_header)
        cut_header = QTableWidgetItem('Cut Amount ($)')
        cut_header.setTextAlignment(Qt.AlignmentFlag.AlignLeft)
        self.table.setHorizontalHeaderItem(1,cut_header)
        
        datas = pandas.read_excel('Utils/New Payout.xlsx')
        while len(datas) < 3:
            datas.loc[len(datas), 'Number'] = float(0)
            datas.loc[len(datas)-1, 'My Cut'] = float(0)
        if datas.loc[len(datas)-1, 'Number'] != 'Total':
            datas.loc[len(datas), 'Number'] = 'Total'
            datas.loc[len(datas)-1, 'My Cut'] = datas['My Cut'].sum()
        datas.to_excel('Utils/New Payout.xlsx', index=False)
        data = datas.tail(3)
        c00 = data.iloc[0,0]
        c01 = round(data.iloc[0,1],2)
        c10 = data.iloc[1,0]
        c11 = round(data.iloc[1,1],2)
        c20 = data.iloc[2,0]
        c21 = round(data.iloc[2,1],2)
        self.table.setItem(0,0,QTableWidgetItem(str(c00)))
        self.table.setItem(0,1,QTableWidgetItem(str(c01)))
        self.table.setItem(1,0,QTableWidgetItem(str(c10)))
        self.table.setItem(1,1,QTableWidgetItem(str(c11)))
        self.table.setItem(2,0,QTableWidgetItem(str(c20)))
        self.table.setItem(2,1,QTableWidgetItem(str(c21)))
        
        #end of both
        
        self.excel = pandas.read_excel("Utils/New Payout.xlsx")
        plt.style.use('seaborn-v0_8')
        self.fig, self.axis = plt.subplots()
        self.canv = FigureCanvasQTAgg(self.fig)
        self.fig.set_size_inches(7,4)
        self.fig.set_facecolor('black')
        self.axis.grid(color= "#15BCD2", alpha= 0.6)
        self.axis.set_facecolor('#2f2f2f')
        plt.xticks(range(0,10,1), color = 'blue')
        plt.yticks([0],color = 'blue')
        plt.xlim(0,10)
        plt.ylim(0,15)
        self.lines = []
        self.ri_list = []
        for i in range(len(self.excel)-1):
            self.line, = self.axis.plot([],[], marker = '^', markerfacecolor = 'red')
            self.lines.append(self.line)
            
        self.animation = FuncAnimation(fig=self.fig,
                                  func=self.update_plot,
                                  frames=50,
                                  interval = 50,
                                  repeat = False)
        

        self.fig_pie = Figure(figsize=(2.5,1), facecolor='black')
        self.ax_pie = self.fig_pie.add_subplot()
        self.ax_pie.pie([1,1], radius=1.2)
        self.canv_pie = FigureCanvasQTAgg(self.fig_pie)
        

        
        number_for_sd = len(self.excel)-1
        column_for_sd = self.excel['My Cut']
        head_sd = column_for_sd.head(number_for_sd)
        sd_head_sd = head_sd.describe()
        table_count = sd_head_sd.iloc[0]
        table_mean = sd_head_sd.iloc[1]
        table_mean = round(table_mean,2)
        table_std = sd_head_sd[2]
        table_std = round(table_std,2)
        self.axis.set_title(f'Total Runs: {table_count}, Average Price: {table_mean}, STD: {table_std}', color = 'yellow')
        
        mlayout.addLayout(vlayout1)
        mlayout.addLayout(vlayout2)
        vlayout1.addLayout(layout2)
        vlayout1.addLayout(form)
        vlayout1.addLayout(layout1)
        layout1.addWidget(self.result_label)
        layout1.addWidget(self.canv_pie)
        layout1.addWidget(self.result_percent, alignment=Qt.AlignmentFlag.AlignRight)
        layout1.addWidget(self.clock_view, alignment=Qt.AlignmentFlag.AlignHorizontal_Mask)
        vlayout1.addWidget(self.b1,alignment=Qt.AlignmentFlag.AlignTop)
        vlayout1.addWidget(self.table,alignment=Qt.AlignmentFlag.AlignTop)
        vlayout1.addWidget(self.canv,alignment=Qt.AlignmentFlag.AlignJustify)
        vlayout2.addLayout(layout0)
        vlayout2.addLayout(layout00)
        layout0.addWidget(minimize_button, alignment=Qt.AlignmentFlag.AlignLeft)
        layout0.addWidget(exit_button, alignment=Qt.AlignmentFlag.AlignRight)
        layout00.addWidget(self.pic_label)
        self.setLayout(mlayout)
        
        self.error_box = QMessageBox()
        self.error_box.addButton('Ok i understand', QMessageBox.ButtonRole.AcceptRole)
        self.conf = self.error_box.addButton('i dont understand!!!', QMessageBox.ButtonRole.HelpRole)
        self.conf.clicked.connect(self.confused)
        self.error_box.setText('Only numbers are allowed')
        self.error_box.setWindowTitle('Error!')
        self.error_box.setWindowIcon(QPixmap('Utils/Cross.png'))
        self.error_box.setDetailedText('Numbers = عدد, tabii i e')
        
        minimize_button.clicked.connect(self.Minimize)
        exit_button.clicked.connect(self.Exit)
        self.b1.clicked.connect(self.calculate)
        self.b1.clicked.connect(self.rotate)
        self.b1.clicked.connect(self.change_picture)
        self.b1.pressed.connect(self.start_button_timer)
        self.b1.released.connect(self.stop_button_timer)
        self.timer2 = QTimer()
        self.timer2.timeout.connect(self.start_excel)
        self.timer_clock.timeout.connect(self.clock_rotate)
        
        self.calculation_error_box = QMessageBox()
        self.calculation_error_box.addButton('ok i understand', QMessageBox.ButtonRole.AcceptRole)
        self.calculation_error_box.setText('You need to calculate something first')
        self.calculation_error_box.setWindowTitle('Error!')
        self.calculation_error_box.setWindowIcon(QPixmap('Utils/png'))
        self.calculation_error_box.setDetailedText('Without calculation nothing can be added to excel')
        
        
        
    def stop_button_timer(self):
        self.timer2.stop()
        
    def start_button_timer(self):
        self.timer2.start(3000)
        
    def confused(self):
        os.startfile(r"C:\Users\Sinister\Desktop\Python\WOW\Utils\ReadMe.docx")
        time.sleep(7)
        os.startfile(r"C:\Users\Sinister\Desktop\Python\WOW\Utils\confused-pictures-uqm6qgmj2550uj5n.jpg")
        
    def change_picture(self):
        pics = ['Utils/9946a4119.jpg', 'Utils/WoW-Midnight-Cinematic-preview.png', 
                'Utils/wow-midnight-lorthemar-theron-cinematic-phone-wallpaper-hd-uhdpaper.com-703@5@h.jpg'
                , 'Utils/wp8924264.jpg']
        y = random.choice(pics)
        self.pic_label.setPixmap(QPixmap(y))
        
    def Exit(self):
        self.a = 3
        self.result_label.setText('')
        self.result_percent.setText('')
        self.canv.setParent(None)
        self.b1.setParent(None)
        self.canv_pie.setParent(None)
        self.clock_view.setFixedSize(0,0)
        self.timer = QTimer()
        self.timer.timeout.connect(self.Exiting)
        self.timer.start(1000)
        
    def Exiting(self):
        if self.a == 0:
            exit()
        else:
            self.result_label.setText(f"GoodLuck and HF..counting in {self.a}")
            self.a -= 1

    def Minimize(self):
        win.showMinimized()
        
    def calculate(self):
        try:
            float(self.input1.text())
            float(self.input2.text())
            float(self.input3.text())
            float(self.input4.text())
            float(self.input5.text())
        except:
            self.error_box.exec()
        else:
            self.price = self.input1.text()
            self.price = float(self.price)
            dollar = self.input2.text()
            dollar = float(dollar)
            self.traded = self.input3.text()
            self.traded = float(self.traded)
            total_runs = self.input4.text()
            total_runs = float(total_runs)
            lower_runs = self.input5.text()
            lower_runs = float(lower_runs)
            a = self.price * 0.95
            b = self.traded / dollar
            if total_runs == 0:
                self.result = (a - b)/2
                self.result = (round((self.result), 3))
                self.result_percent_in_cal = round((float(self.result)/float(self.price))*100)
                self.result_label.setText(str(self.result))
                self.other_booster_cut = a - (self.result + self.traded/dollar)
                labelha = ['Your cut','Partner cut' ,'Others Cut']
                numbers = np.array([self.result, self.other_booster_cut, self.traded/dollar])
                self.ax_pie.clear()
                self.ax_pie.pie(numbers, labels= labelha, radius=1.2, textprops={'color': 'red'}, colors=['Green', 'blue','yellow'], autopct='%1.0f%%')
                self.canv_pie.draw()
            else:
                self.result = ((a-b)/total_runs)* lower_runs
                self.result = str(round(self.result,3))
                self.result_label.setText(self.result)
                self.result_percent_in_cal = round((float(self.result)/float(self.price))*100)
                self.other_booster_cut = a - (float(self.result) + self.traded/dollar) 
                labelha = ['Your cut','Partner cut' ,'Others Cut']
                numbers = np.array([self.result, self.other_booster_cut, self.traded/dollar])
                self.ax_pie.clear()
                self.ax_pie.pie(numbers, labels= labelha, radius=1.2, textprops={'color': 'red'}, colors=['Green', 'blue','yellow'], autopct='%1.0f%%')
                self.canv_pie.draw()
    def rotate(self):
        self.arrow_degree = 0
        self.rotation = 360 * (float(self.result)/float(self.price)) 
        self.timer_clock.start(50)
        
    def clock_rotate(self):
        self.clock_hand.setRotation(self.arrow_degree)
        if self.arrow_degree > self.rotation:
            self.result_percent.setText(str(f"{self.result_percent_in_cal}%"))
            self.timer_clock.stop()
        else:
            self.arrow_degree += 3
            
    def start_excel(self):
        self.timer2.stop()
        excel = pandas.read_excel('Utils/New Payout.xlsx')
        new_row = len(excel)
        for i in range(3):
            if excel.loc[i, 'Number'] == float(0):
                excel.loc[i, 'Number'] = i+1
                excel.loc[i, 'My Cut'] = float(self.result)
                datas = excel.tail(3)
                excel.loc[2, 'Number'] = 'Total'
                excel.loc[2, 'My Cut'] = excel['My Cut'].sum()
                excel.to_excel('Utils/New Payout.xlsx', index= False)
                c00 = excel.iloc[0,0]
                c01 = excel.iloc[0,1]
                c10 = excel.iloc[1,0]
                c11 = excel.iloc[1,1]
                c20 = excel.iloc[2,0]
                c21 = excel.iloc[2,1]
                self.table.setItem(0,0,QTableWidgetItem(str(c00)))
                self.table.setItem(0,1,QTableWidgetItem(str(c01)))
                self.table.setItem(1,0,QTableWidgetItem(str(c10)))
                self.table.setItem(1,1,QTableWidgetItem(str(c11)))
                self.table.setItem(2,0,QTableWidgetItem(str(c20)))
                self.table.setItem(2,1,QTableWidgetItem(str(c21)))
                try:
                    for i in range(3,10,1):
                       if excel.loc[i, 'Number'] == "Total":
                          excel.loc[i, 'Number'] = ''
                          excel.loc[i, 'My Cut'] = ''
                          excel.to_excel('Utils/New Payout.xlsx', index= False)
                          break
                except:
                    excel.to_excel('Utils/New Payout.xlsx', index= False)
                    c00 = excel.iloc[0,0]
                    c01 = excel.iloc[0,1]
                    c10 = excel.iloc[1,0]
                    c11 = excel.iloc[1,1]
                    c20 = excel.iloc[2,0]
                    c21 = excel.iloc[2,1]
                    self.table.setItem(0,0,QTableWidgetItem(str(c00)))
                    self.table.setItem(0,1,QTableWidgetItem(str(c01)))
                    self.table.setItem(1,0,QTableWidgetItem(str(c10)))
                    self.table.setItem(1,1,QTableWidgetItem(str(c11)))
                    self.table.setItem(2,0,QTableWidgetItem(str(c20)))
                    self.table.setItem(2,1,QTableWidgetItem(str(c21)))
                    break
        else:
            excel.loc[new_row-1, 'Number'] = len(excel)
            excel.loc[new_row-1, 'My Cut'] = float(self.result)
            total = round(excel['My Cut'].sum(),2)
            excel.loc[new_row, 'Number'] = 'Total'
            excel.loc[new_row, 'My Cut'] = total
            datas = excel.tail(3)
            c00 = datas.iloc[0,0]
            c01 = datas.iloc[0,1]
            c10 = datas.iloc[1,0]
            c11 = datas.iloc[1,1]
            c20 = datas.iloc[2,0]
            c21 = datas.iloc[2,1]
            self.table.setItem(0,0,QTableWidgetItem(str(c00)))
            self.table.setItem(0,1,QTableWidgetItem(str(c01)))
            self.table.setItem(1,0,QTableWidgetItem(str(c10)))
            self.table.setItem(1,1,QTableWidgetItem(str(c11)))
            self.table.setItem(2,0,QTableWidgetItem(str(c20)))
            self.table.setItem(2,1,QTableWidgetItem(str(c21)))
            excel.to_excel('Utils/New Payout.xlsx', index=False)
            
    def update_plot(self,frame):
        for i,line in enumerate(self.lines,1):
            ri = float(self.excel.iloc[i-1,1]) #type: ignore
            x = np.full(50,i)
            y = np.linspace(0,ri,50)
            line.set_data(x[:frame],y[:frame])
            if frame == 49:
                for i,line in enumerate(self.lines):
                    ri = float(self.excel.iloc[i,1]) #type: ignore
                    self.ri_list.append(ri)
                    if len(self.ri_list) == len(self.excel)-1:
                        self.ri_list.sort()
                        plt.yticks(self.ri_list)
                        self.axis.grid(axis='y', color = '#00ff00')
            
        return self.lines
        
        
        

win = wow()
win.move(500,10)
win.show()
app.exec()