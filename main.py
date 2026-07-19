from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
class NYPT(App):
    def build(self):
        abs=BoxLayout(orientation="horizontal")
        bx1=FloatLayout()
        bxlin=BoxLayout(orientation="vertical",padding=-120,spacing=-123) 
        bxlin2=FloatLayout()
        bx2=FloatLayout()
        
        hint1=Button(text="play",color='red',size_hint=(None,None),x=587,y=500,size=(40,30),font_size=17)
        hint2=Button(text="play",color='red',size_hint=(None,None),x=657,y=402,size=(40,30),font_size=17)
        hint3=Button(text="play",color='red',size_hint=(None,None),x=558,y=301,size=(40,30),font_size=17)
        hint4=Button(text="play",color='red',size_hint=(None,None),x=570,y=202,size=(40,30),font_size=17)
        self.tt=Label(text="",font_size=23,x=880,y=-281)
        hint1.bind(on_press=self.on_click_one)
        self.tt2=Label(text="",font_size=23,x=890,y=-281)
        hint2.bind(on_press=self.on_click_two)
        self.tt3=Label(text="",font_size=23,x=876,y=-281)
        hint3.bind(on_press=self.on_click_three)
        self.tt4=Label(text="",font_size=23,x=913.9,y=-281)
        hint4.bind(on_press=self.on_click_four)
        
        frame1=Label(text="_",color='red',font_size=80,x=720,y=257)
        frame2=Label(text="_",color='red',font_size=80,x=750,y=257)
        frame3=Label(text="_",color='red',font_size=80,x=780,y=257)
        frame4=Label(text="_",color='red',font_size=80,x=810,y=257)
        frame5=Label(text="_",color='red',font_size=80,x=840,y=257)
        frame6=Label(text="_",color='red',font_size=80,x=870,y=257)
        frame7=Label(text="_",color='red',font_size=80,x=900,y=257)
        frame8=Label(text="_",color='red',font_size=80,x=920,y=257)
        frame9=Label(text="_",color='red',font_size=80,x=955.4,y=257)
        frame10=Label(text="_",color='red',font_size=80,x=980,y=257)
        frame11=Label(text="_",color='red',font_size=80,x=1010,y=257)
        frame12=Label(text="_",color='red',font_size=80,x=1044,y=257)
        frame13=Label(text="_",color='red',font_size=80,x=1079,y=257)
        frame14=Label(text="_",color='red',font_size=80,x=1101,y=257)
        frame15=Label(text="_",color='red',font_size=80,x=1136.8,y=257)
        frame16=Label(text="_",color='red',font_size=80,x=1170,y=257)
        frame17=Label(text="_",color='red',font_size=80,x=1200,y=257)
        frame18=Label(text="_",color='red',font_size=80,x=1210,y=257)
        frameunder=Label(text="_",color='red',font_size=1198.8,x=965.49,y=170)
        
        self.lin1=Label(text="|")
        self.lin2=Label(text="|")
        self.lin3=Label(text="|")
        self.lin4=Label(text="|")
        self.lin5=Label(text="|")
        self.lin6=Label(text="|")
        self.lin7=Label(text="|")
        self.lin8=Label(text="|")
        self.lin9=Label(text="|")
        self.lin10=Label(text="|")
        self.lin11=Label(text="|")
        self.lin12=Label(text="|")
        self.lin13=Label(text="|")
        self.lin14=Label(text="|")
        self.lin15=Label(text="|")
        self.lin16=Label(text="|")
        self.lin17=Label(text="|")
        self.lin18=Label(text="|")
        self.lin19=Label(text="|")
        self.lin20=Label(text="|")
        self.lin21=Label(text="|")
        self.lin22=Label(text="|")
        self.lin23=Label(text="|")
        self.lin24=Label(text="|")
        
        a=Label(text="|",x=1230,y=198,font_size=80,color='red')
        b=Label(text="|",x=1230,y=130,font_size=80,color='red')
        c=Label(text="|",x=1230,y=62.4,font_size=80,color='red')
        d=Label(text="|",x=1230,y=-4.7,font_size=80,color='red')
        e=Label(text="|",x=1230,y=-72,font_size=80,color='red')
        f=Label(text="|",x=1230,y=-140,font_size=80,color='red')
        g=Label(text="|",x=1230,y=-205,font_size=80,color='red')
        
        a1=Label(text="|",x=700,y=198,font_size=80,color='red')
        b1=Label(text="|",x=700,y=130,font_size=80,color='red')
        c1=Label(text="|",x=700,y=62.4,font_size=80,color='red')
        d1=Label(text="|",x=700,y=-4.7,font_size=80,color='red')
        e1=Label(text="|",x=700,y=-72,font_size=80,color='red')
        f1=Label(text="|",x=700,y=-140,font_size=80,color='red')
        g1=Label(text="|",x=700,y=-205,font_size=80,color='red')
        
        self.w1=Label(text="WELLCOME TO MY APP",x=123,y=400)
        self.w2=Label(text="THIS IS THE SONGS OF",x=123,y=300)
        self.w3=Label(text="PTK raps",x=123,y=200)
        self.w4=Label(text="Which is the best",x=123,y=100)
        self.b1=Label(text="LAN MA ATAR(SINGER JC DOUBLE C)",x=123,y=0)
        self.b2=Label(text="PRODIGAL BLUES(JC DOUBLE C/original Billy Idol)",x=123,y=-100)
        self.b3=Label(text="What is life(singer JC DOUBLE C)",x=123,y=-200)
        self.b4=Label(text="LIFE WITHOUT A WORD(singer JC)",x=123,y=-300)
        self.n=Label(text="NAME = HTET WAI YAN",x=900,y=200)
        self.l=Label(text="self information = Street Life Gang Ster",x=986,y=100)
        self.b=Label(text="block list = nothing",x=872,y=0)
        self.age=Label(text="age = 20",x=816,y=-100)
        self.p=Label(text="place = Singpore",x=867,y=-200)
        
        bx1.add_widget(self.w1)
        bx1.add_widget(self.w2)
        bx1.add_widget(self.w3)
        bx1.add_widget(self.w4)
        bx1.add_widget(hint1)
        bx1.add_widget(hint2)
        bx1.add_widget(hint3)
        bx1.add_widget(hint4)
        bx2.add_widget(self.b1)
        bx2.add_widget(self.b2)
        bx2.add_widget(self.b3)
        bx2.add_widget(self.b4)
        bx2.add_widget(self.n)
        bx2.add_widget(self.l)
        bx2.add_widget(self.b)
        bx2.add_widget(self.age)
        bx2.add_widget(self.p)
        
        bx2.add_widget(frame1)
        bx2.add_widget(frame2)
        bx2.add_widget(frame3)
        bx2.add_widget(frame4)
        bx2.add_widget(frame5)
        bx2.add_widget(frame6)
        bx2.add_widget(frame7)
        bx2.add_widget(frame8)
        bx2.add_widget(frame9) 
        bx2.add_widget(frame10)
        bx2.add_widget(frame11)
        bx2.add_widget(frame12)
        bx2.add_widget(frame13)
        bx2.add_widget(frame14)
        bx2.add_widget(frame15)
        bx2.add_widget(frame16)
        bx2.add_widget(frame17)
        bx2.add_widget(frame18)
        
        bx2.add_widget(frameunder)
        
        bxlin.add_widget(self.lin1)
        bxlin.add_widget(self.lin2)
        bxlin.add_widget(self.lin3)
        bxlin.add_widget(self.lin4)
        bxlin.add_widget(self.lin5)
        bxlin.add_widget(self.lin6)
        bxlin.add_widget(self.lin7)
        bxlin.add_widget(self.lin8)
        bxlin.add_widget(self.lin9)
        bxlin.add_widget(self.lin10)
        bxlin.add_widget(self.lin11)
        bxlin.add_widget(self.lin12)
        bxlin.add_widget(self.lin13)
        bxlin.add_widget(self.lin14)
        bxlin.add_widget(self.lin15)
        bxlin.add_widget(self.lin16)
        bxlin.add_widget(self.lin17)
        bxlin.add_widget(self.lin18)
        bxlin.add_widget(self.lin19)
        bxlin.add_widget(self.lin20)
        bxlin.add_widget(self.lin22)
        bxlin.add_widget(self.lin23)
        bxlin.add_widget(self.lin24)
        
        bxlin2.add_widget(a)
        bxlin2.add_widget(b)
        bxlin2.add_widget(c)
        bxlin2.add_widget(d)
        bxlin2.add_widget(e)
        bxlin2.add_widget(f)
        bxlin2.add_widget(g)
        
        bxlin2.add_widget(a1)
        bxlin2.add_widget(b1)
        bxlin2.add_widget(c1)
        bxlin2.add_widget(d1)
        bxlin2.add_widget(e1)
        bxlin2.add_widget(f1)
        bxlin2.add_widget(g1)
        
        bx2.add_widget(self.tt)
        bx2.add_widget(self.tt2)
        bx2.add_widget(self.tt3)
        bx2.add_widget(self.tt4)
        
        abs.add_widget(bx1)
        abs.add_widget(bxlin)
        abs.add_widget(bx2)
        abs.add_widget(bxlin2)
    
        return abs
    
    def on_click_one(self,instance):
        self.tt.text="APP IS PLAYING(Lan MA Htar)"
        self.tt2.text=""
        self.tt3.text=""
        self.tt4.text=""
    
    def on_click_two(self,instance):
        self.tt2.text="APP IS PLAYING(Prodigal Blues)"
        self.tt.text=""
        self.tt3.text=""
        self.tt4.text=""
    
    def on_click_three(self,instance):
        self.tt3.text="APP IS PLAYING(What Is Life)"
        self.tt.text=""
        self.tt2.text=""
        self.tt4.text=""
    
    def on_click_four(self,instance):
        self.tt4.text="APP IS PLAYING(Life without a word)"
        self.tt.text=""
        self.tt2.text=""
        self.tt3.text=""

if __name__ == "__main__":
    NYPT().run()
