from kivy.uix.button import Button 
import pyodbc
import pywhatkit
import pywhatkit as pwk
import os
import operator
import time
from threading import Event
import threading
from kivy.animation import Animation
from kivy.graphics import Color, Rectangle
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.screenmanager import  ScreenManager , Screen
from kivy.uix.scatter import Scatter
from kivy.uix.image import Image
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import ListProperty

Window.size=(400,600)
Window.clearcolor=(  1, 0, 0,1)
 
connection =pyodbc.connect( 'DRIVER={SQL Server};'
                                'Server=SQL5110.site4now.net;'
                                'Database=db_ac3d8b_mkstil1;'
                                'UID=db_ac3d8b_mkstil1_admin;'
                                'PWD=Tijoment24;'
                                'TrustServerCertificate=yes;'
        )
cursor =connection.cursor()
 

 

class MainWindow(Screen):
    pass

class PayWindow(Screen):
    def col1(self,instance,value):
        cursor.execute('SELECT * FROM chega_table ')
        db=cursor.fetchall() 
        mobil="+22231713556"
         
        prix = [
            float(db[i][2]) if db[i][2] is not None else 0.0
            for i in range(1, 37)
        ]

        (
            prix1, prix2, prix3, prix4, prix5, prix6,
            prix7, prix8, prix9, prix10, prix11, prix12,
            prix13, prix14, prix15, prix16, prix17, prix18,
            prix19, prix20, prix21, prix22, prix23, prix24,
            prix25, prix26, prix27, prix28, prix29, prix30,
            prix31, prix32, prix33, prix34, prix35, prix36
        ) = prix

        ###
        cursor.execute('SELECT * FROM gaz_table ')
        db1=cursor.fetchall() 
        mobil="+22231713556"
         
        prixGaz = [
            float(db1[i][2]) if db1[i][2] is not None else 0.0
            for i in range(1, 37)
        ]

        (
            prix1, prix2, prix3, prix4, prix5, prix6,
            prix7, prix8, prix9, prix10, prix11, prix12,
            prix13, prix14, prix15, prix16, prix17, prix18,
            prix19, prix20, prix21, prix22, prix23, prix24,
            prix25, prix26, prix27, prix28, prix29, prix30,
            prix31, prix32, prix33, prix34, prix35, prix36
        ) = prixGaz

        










        prixg=0

         
         
         
        if value==True :
            #pywhatkit.sendwhatmsg_instantly(mobil,str(prixg))


            
            for i in range(1, 41):
                #filename = f"chega{str(i).zfill(2)}.png"
                filename = f"chega0{i}.png"
                if os.path.exists(filename):
                    try:
                        print(f"Sending {filename}...")
                        pwk.sendwhats_image(mobil, filename)
                        prixg += prix[i-1]
                        time.sleep(5)

                        os.remove(filename)
                        print(f"{filename} sent and deleted ✅")

                    except Exception as e:
                        print(f"Error sending {filename}: {e}")

       


            
            for i in range(1, 41):
                #filename = f"chega{str(i).zfill(2)}.png"
                filename = f"gaz0{i}.png"
                if os.path.exists(filename):
                    try:
                        print(f"Sending {filename}...")
                        pwk.sendwhats_image(mobil, filename)
                        prixg += prixGaz[i-1]
                        time.sleep(5)

                        os.remove(filename)
                        print(f"{filename} sent and deleted ✅")

                    except Exception as e:
                        print(f"Error sending {filename}: {e}")

             # Send total price
        pywhatkit.sendwhatmsg_instantly(mobil, str(prixg))


  
            
class ChegaWindow(Screen):

    cursor.execute('SELECT * FROM chega_table ')
    db=cursor.fetchall() 

    chph_list = [row[1] for row in db[1:37]]
    
    
    for i, chph in enumerate(chph_list, start=1):
        with open(f'chega{i}.png', 'wb') as f:
            f.write(chph)
  
     
  
    def col(self, index, value):
        cursor.execute('SELECT * FROM chega_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prix = db[index][2]       # السعر

        filename = f"chega{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'chega{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixchega[i-1] if i-1 < len(app.prixchega) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid)     
     
             






class Gazwindow(Screen):
     
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid)              

class Moufwindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Shoswindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Backwindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Childwindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Womthwindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid)     

class Diverswindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Dresswindow(Screen):
    cursor.execute('SELECT * FROM gaz_table ')
    db=cursor.fetchall() 

    gzph_list = [row[1] for row in db[1:37]]
    
    
    for i, gzph in enumerate(gzph_list, start=1):
        with open(f'gaz{i}.png', 'wb') as f:
            f.write(gzph)

    def col(self, index, value):
        cursor.execute('SELECT * FROM gaz_table ')
        db=cursor.fetchall() 

        img_data = db[index][1]   # الصورة من DB
        prixgaz = db[index][2]       # السعر

        filename = f"gaz{str(index).zfill(2)}.png"

        btn = self.buttons.get(index)   # ⭐ نجيب الزر الصحيح

        if not btn:
           return

        if value:  # Checkbox ON
            btn.background_color = (0, 1, 0, 1)

            with open(filename, 'wb') as f:
                f.write(img_data)

        else:  # Checkbox OFF
            btn.background_color = (0,0,0.5,1)

            if os.path.exists(filename):
                os.remove(filename)
     
    zoomed_scatter = None
    original_parent = None
    original_index = None

     

    def update_rect(self, *args):
        self.fade_rect.size = Window.size
        self.fade_rect.pos = self.pos

    def toggle_zoom(self, sc, *args):
        

         
        # 🔽 رجوع للوضع الطبيعي
        if self.zoomed_scatter == sc:

            self.remove_widget(sc)
            self.original_parent.add_widget(sc, index=self.original_index)

            sc.size_hint = (1, None)

            Animation(
                height=self.height * 0.7,
                scale=1,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = None
            return

        # 🔼 تكبير ملء الشاشة
        if self.zoomed_scatter is None:

            self.original_parent = sc.parent
            self.original_index = self.original_parent.children.index(sc)

            self.original_parent.remove_widget(sc)
            self.add_widget(sc)

            sc.size_hint = (None, None)
            sc.scale = 1
            sc.pos = (0, 0)

            Animation(
                width=Window.width,
                height=Window.height,
                d=0.25
            ).start(sc)

            self.zoomed_scatter = sc
          
     
    def on_enter(self):
        self.buttons = {}
        box = self.ids.main_box
        box.clear_widgets()  # مسح أي عناصر قديمة

        for i in range(1, 37):  # 40 صورة
            # --- Scatter مع Image ---
            sc = Scatter(
                do_rotation=False,
                do_translation=False,
                scale_min=1,
                scale_max=2,
                size_hint=(1, None),
                height=self.height * 0.7,  # نصف ارتفاع الشاشة
                auto_bring_to_front=False
            )

            img = Image(
                source=f'gaz{i}.png',
                size_hint=(None, None),
                fit_mode='fill'
            )

            # ربط حجم الصورة بحجم Scatter بعد أن يتم رسمه
            def resize_img(instance, value, img=img):
                img.size = instance.size

            sc.bind(width=resize_img, height=resize_img)
            
            sc.bind(on_touch_down=lambda instance, touch, sc=sc: self.toggle_zoom(sc) if instance.collide_point(*touch.pos) else None) 
            container = BoxLayout(
              orientation='vertical',
              size_hint=(1, 1),
              padding=(0, 40, 0, 0)  # 👈 مسافة من الأعلى
          )

            container.add_widget(img)
            sc.add_widget(container)

            box.add_widget(sc)

             

            # --- GridLayout أسفل الصورة: Button + CheckBox ---
            grid = GridLayout(cols=2, size_hint=(1, None), height=30, spacing=10)
           
            app = App.get_running_app()  # الحصول على التطبيق
            
            price = app.prixgaz[i-1] if i-1 < len(app.prixgaz) else 0
            text = f"Prix: {price} RUM"

            btn = Button(
                text=text,
                font_size=30, 
                size_hint=(1, None),
                height=30,
                background_color=(0,0,0.5,1),
                background_down= '',
            )
            self.buttons[i] = btn
            cb = CheckBox(size_hint=(None, None), width=70, height=30,background_checkbox_normal="imagicon.png")
            cb.bind(active=lambda inst, val, x=i: self.col(x, val))

            grid.add_widget(btn)
            grid.add_widget(cb)

            box.add_widget(grid) 

class Windowmaneger(ScreenManager):
    pass
 
 
class myapp(App):
    
    prixchega = ListProperty([])
     

     

    def load_price(self):
        cursor.execute("SELECT * FROM chega_table")
        rows = cursor.fetchall()
        self.prixchega = [float(r[2] or 0) for r in rows[:36]]
    
    prixgaz = ListProperty([])

    def load_prices(self):
        cursor.execute("SELECT * FROM gaz_table")
        rows = cursor.fetchall()
        self.prixgaz = [float(r[2] or 0) for r in rows[:36]]


    cursor.execute('SELECT * FROM imagebtn ')
    image_db=cursor.fetchall() 
    
    btnchgph=image_db[1][1]
    btngzh=image_db[2][1]
    btnmofph=image_db[3][1]
    btnvshosph=image_db[4][1]
    btndressph=image_db[5][1]
    btnbackph=image_db[6][1]
    btnchildph=image_db[7][1]
    btnwomthph=image_db[8][1]
    btndiverph=image_db[9][1]
  

    with open('btnchg.png','wb') as f:
        f.write(btnchgph)

    with open('btngz.png','wb') as f:
        f.write(btngzh)
    
    with open('btnmof.png','wb') as f:
        f.write(btnmofph)

    with open('btnvshos.png','wb') as f:
        f.write(btnvshosph)

    with open('btndress.png','wb') as f:
        f.write(btndressph)
    
    with open('btnback.png','wb') as f:
        f.write(btnbackph)

    with open('btnchild.png','wb') as f:
        f.write(btnchildph)

    with open('btnwomth.png','wb') as f:
        f.write(btnwomthph)
    
    with open('btndiver.png','wb') as f:
        f.write(btndiverph)

    #
    cprix='0'

    zoomed = False

    def toggle_zoom(self):
        sc = self.root.get_screen("chega").ids.sc
        if not self.zoomed:
            sc.scale = 1.8   # تكبير
            self.zoomed = True
        else:
            sc.scale = 1     # رجوع للحجم الطبيعي
            self.zoomed = False

    def build(self):
        self.title='divers'
        self.icon="chegaicon.ico"
        
        self.load_prices()
        self.load_price()
        return Builder.load_file("myapp.kv")
    
         
if __name__== '__main__':

    myapp().run()
