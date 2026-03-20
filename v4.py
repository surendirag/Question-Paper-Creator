import flet as ft
import os
path="C:\\Users\\PC\\question_papers_folders"
if not os.path.exists(path):
    os.makedirs(path)
import mysql.connector as pym
mycon=pym.connect(host="localhost",username="root",password="",database="qb")
cur=mycon.cursor()
acc=[]
import random
def main(page: ft.Page):
    def home():
        page.title = "Welcome Page"
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        
    
        # Welcome text
        welcome_text = ft.Text(
            "Welcome!",
            size=30,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER,
        )
    
        # Description text
        description = ft.Text(
            "Join us to explore amazing content",
            size=16,
            text_align=ft.TextAlign.CENTER,
        )
    
        # Buttons
        login_button = ft.ElevatedButton(text="Login", width=200, on_click=lambda _:page.go("/login"))
        signup_button = ft.ElevatedButton(text="Register", width=200, on_click=lambda _: page.go("/register"))
        
        # Layout
        page.add(
            ft.Column(
                [
                    welcome_text,
                    description,
                    ft.Row(
                        [login_button, signup_button],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=20,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
            )
        )
    def base():
        page.controls.clear()
        page.title = "Elegant Homepage"
        page.scroll = ft.ScrollMode.AUTO  # Enable scrolling if needed
        #encoding
        q="create table if not exists {}(name varchar(20),address varchar(30))".format(acc[3])
        cur.execute(q)
        mycon.commit()
        featuures=[]
        q="select * from {}".format(acc[3])
        cur.execute(q)
        res=cur.fetchall()
        for i in res:
            x=ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(name=ft.icons.LIGHTBULB, color=ft.colors.BLUE, size=40),
                                        ft.Text(i[0], size=18, weight=ft.FontWeight.BOLD),
                                        ft.Text(i[1], text_align=ft.TextAlign.CENTER),
                                    ],
                                    spacing=10,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                ),
                                width=180,
                                height=180,
                                bgcolor=ft.colors.LIGHT_BLUE_100,
                                border_radius=10,
                                padding=ft.Padding(10, 10, 10, 10),
                            )
            featuures.append(x)
        x=ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(name=ft.icons.ADD, color=ft.colors.BLUE, size=40),
                                    ],
                                    spacing=10,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                                width=180,
                                height=180,
                                bgcolor=ft.colors.LIGHT_BLUE_100,
                                border_radius=10,
                                padding=ft.Padding(10, 10, 10, 10),
                                on_click=lambda _:page.go("/qp")
                            )
        featuures.append(x)

        # Header Section
        header = ft.Container(
            content=ft.Row(
                [
                    ft.Text(acc[3].title(), size=30, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                    ft.Row(
                        [
                            ft.TextButton(text="Settings", style=ft.ButtonStyle(color=ft.colors.WHITE),on_click=lambda _:page.go("/settings"),disabled=False),
                            ft.TextButton(text="About Us", style=ft.ButtonStyle(color=ft.colors.WHITE),on_click=lambda _:page.go("/about us")),
                            ft.TextButton(text="Contact", style=ft.ButtonStyle(color=ft.colors.WHITE),on_click=lambda _:page.go("/contact")),
                        ],
                        alignment=ft.MainAxisAlignment.END,
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            bgcolor=ft.colors.TEAL_ACCENT_700,
            padding=ft.Padding(20, 10, 20, 10),
        )

        # Welcome Section
        welcome_section = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "Create Question Papers with ease!",
                        size=32,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.BLUE_GREY_900,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        "Explore our features and learn more about what we offer. "
                        "We provide top-notch services and amazing opportunities to our users to create the best question papers.",
                        size=18,
                        text_align=ft.TextAlign.CENTER,
                        color=ft.colors.GREY,
                    ),
                ],
                spacing=10,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.Padding(40, 40, 40, 40),
        )

        # Features Section
        features = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Your Question Papers", size=28, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_GREY_900),
                    ft.Row(
                            featuures
                        ,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=20,
                        wrap=True
                    ),
                ],
                spacing=30,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            padding=ft.Padding(40, 40, 40, 40),
        )

        # Footer Section
        footer = ft.Container(
            content=ft.Text(
                "© 2024 My Website - All Rights Reserved",
                size=14,
                color=ft.colors.WHITE,
                text_align=ft.TextAlign.CENTER,
            ),
            bgcolor=ft.colors.TEAL_ACCENT_700,
            padding=ft.Padding(10, 10, 10, 10),
            width=page.width
        )

        # Adding content to the page
        page.add(
            header,
            welcome_section,
            features,
            footer,
        )
                        
    def route_change(route):
        if page.route == "/login":
                # Captcha generation
                def generate_captcha():
                    first = random.randint(1, 9)
                    second = random.randint(1, 9)
                    return f"{first} + {second}", first + second

                captcha_text, captcha_result = generate_captcha()

                # Captcha validation
                def validate_login(e):
                    q="select * from acc where  username='{}'".format(username_field.value)
                    cur.execute(q)
                    res=cur.fetchall()
                    if any(res) and username_field.value == res[0][3] and password_field.value == res[0][4]:
                        if captcha_field.value == str(captcha_result):
                            status_label.value = "Login Successful!"
                            status_label.color = ft.colors.GREEN
                            global acc
                            acc=res[0]
                            page.views.pop()
                            base()
                        else:
                            status_label.value = "Invalid captcha. Try again!"
                            status_label.color = ft.colors.RED
                    else:
                        status_label.value = "Please fill all fields correctly!"
                        status_label.color = ft.colors.RED
                    page.update()

                # UI components
                username_field = ft.TextField(label="Username", width=300, autofocus=True)
                password_field = ft.TextField(label="Password", password=True, width=300)
                captcha_field = ft.TextField(label="Captcha", width=200)
                captcha_label = ft.Text(value=f"Solve: {captcha_text}", size=16)
                login_button = ft.ElevatedButton(text="Login", on_click=validate_login)
                status_label = ft.Text("", size=14)
                page.views.append(
                    ft.View(
                        "/login",
                        [
                            ft.AppBar(title=ft.Text("login")),
                            ft.Container(
                content=ft.Column(
                    [
                        ft.Text("Login", size=30, weight=ft.FontWeight.BOLD),
                        username_field,
                        password_field,
                        ft.Row([captcha_label, captcha_field], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
                        login_button,
                        status_label,
                    ],
                    spacing=20,
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                width=400,
                padding=20,
                bgcolor=ft.colors.WHITE,
                border_radius=ft.border_radius.all(10),
                shadow=ft.BoxShadow(
                    spread_radius=4,
                    blur_radius=10,
                    color=ft.colors.with_opacity(0.2, ft.colors.BLACK),
                ),
            )
                            
                        ]
                        ,
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ))
        elif page.route=="/register":
            # Captcha generation
            def generate_captcha():
                first = random.randint(1, 9)
                second = random.randint(1, 9)
                return f"{first} + {second}", first + second

            captcha_text, captcha_result = generate_captcha()

            # Form validation and registration logic
            def register_user(e):
                if (
                    name_field.value
                    and institution_field.value
                    and subject_field.value
                    and username_field.value
                    and password_field.value
                    and confirm_password_field.value
                    and phone_field.value
                    and captcha_field.value
                  ):
                    if password_field.value != confirm_password_field.value:
                        status_label.value = "Passwords do not match!"
                        status_label.color = ft.colors.RED
                    elif captcha_field.value != str(captcha_result):
                        status_label.value = "Invalid captcha. Try again!"
                        status_label.color = ft.colors.RED
                    elif len(password_field.value)<5:
                        status_label.value = "Password must be greater than 4 letters."
                        status_label.color = ft.colors.RED
                    else:
                        try:
                            flag=True
                            q="insert into acc values('{}','{}','{}','{}','{}',{})".format(name_field.value,
                            institution_field.value,
                            subject_field.value,
                            username_field.value,
                            password_field.value,
                            phone_field.value)
                            cur.execute(q)
                            mycon.commit()
                        except:
                            status_label.value = "Username has been taken"
                            status_label.color = ft.colors.RED
                            flag=False
                        
                        if flag==True:
                            status_label.value = "Registration Successful!"
                            status_label.color = ft.colors.GREEN
                            q="select * from acc where  username='{}'".format(username_field.value)
                            cur.execute(q)
                            res=cur.fetchall()
                            global acc
                            acc=res[0]
                            page.views.pop()
                            base()
                else:
                    status_label.value = "Please fill all fields!"
                    status_label.color = ft.colors.RED
                status_label.update()
             # UI components
            name_field = ft.TextField(label="Name", width=300)
            institution_field = ft.TextField(label="Institution", width=300)
            subject_field = ft.TextField(label="Subject", width=300)
            username_field = ft.TextField(label="Username", width=300)
            password_field = ft.TextField(label="Password", password=True, width=300)
            confirm_password_field = ft.TextField(label="Confirm Password", password=True, width=300)
            phone_field = ft.TextField(label="Phone Number", width=300)
            captcha_field = ft.TextField(label="Captcha", width=200)
            captcha_label = ft.Text(value=f"Solve: {captcha_text}", size=16)
            register_button = ft.ElevatedButton(text="Register", on_click=register_user)
            status_label = ft.Text("", size=14)
            page.views.append(ft.View("/register",[ft.AppBar(title=ft.Text("Register")),ft.Container(content=ft.Column(
                        [
                            ft.Text("Register", size=30, weight=ft.FontWeight.BOLD),
                            name_field,
                            institution_field,
                            subject_field,
                            username_field,
                            password_field,
                            confirm_password_field,
                            phone_field,
                            ft.Row([captcha_label, captcha_field], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
                            register_button,
                            status_label,
                        ],
                        spacing=20,
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    width=500,
                    padding=20,
                    margin=ft.margin.symmetric(vertical=30),
                    bgcolor=ft.colors.WHITE,
                    border_radius=ft.border_radius.all(10),
                    shadow=ft.BoxShadow(
                        spread_radius=4,
                        blur_radius=10,
                        color=ft.colors.with_opacity(0.2, ft.colors.BLACK),
                    ))

                    ],
                        vertical_alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,scroll=ft.ScrollMode.ALWAYS))
        elif page.route=="/qp":
            listtiles=[]
            def getqp(e):
                qptile.clear()
                q="select * from {}".format(acc[1])
                cur.execute(q)
                res=cur.fetchall()
                for i in res:
                    x=ft.ListTile(title=ft.Text(i[0]))
                    qptile.append(x)
                x=ft.ElevatedButton(text='see papers',on_click=getqp)
                qptile.append(x)
                x=ft.ElevatedButton(text='new qp',on_click=lambda _:page.go("/qp"))
                qptile.append(x)
                page.update()
            def add(e):
                qp.append(e.control.title.value)
                header="\t\t{}\n\n".format(acc[1])
                theqptext.value=header.title()
                j=1
                for i in qp:
                    theqptext.value=theqptext.value+"\n"+str(j)+". "+i
                    j+=1
                page.update()
            def classch(e):
                listtiles.clear()
                x=ft.ListTile(title=ft.Text("Class"))
                listtiles.append(x)
                q="select distinct class from info"
                cur.execute(q)
                iterable=cur.fetchall()
                for i in iterable:
                    x=ft.ListTile(title=ft.Text(i[0]),on_click=subch)
                    listtiles.append(x)
                ques_col.controls=listtiles
                page.update()
                
            def subch(e):
                listtiles.clear()
                x=ft.ListTile(title=ft.Text("Subject"))
                listtiles.append(x)
                x=ft.ListTile(leading=ft.IconButton(icon=ft.icons.ARROW_BACK),title=ft.Text("Back"),on_click=classch)
                listtiles.append(x)
                q="select distinct sub from info"
                cur.execute(q)
                iterable=cur.fetchall()
                for i in iterable:
                    x=ft.ListTile(title=ft.Text(i[0]),on_click=lnch)
                    listtiles.append(x)
                ques_col.controls=listtiles
                page.update()
            def lnch(e):
                listtiles.clear()
                x=ft.ListTile(title=ft.Text("Lesson"))
                listtiles.append(x)
                x=ft.ListTile(leading=ft.IconButton(icon=ft.icons.ARROW_BACK),title=ft.Text("Back"),on_click=subch)
                listtiles.append(x)
                q="select distinct lesson from info where sub='{}'".format(e.control.title.value)
                cur.execute(q)
                iterable=cur.fetchall()
                for i in iterable:
                    x=ft.ListTile(title=ft.Text(i[0]),on_click=qnch)
                    listtiles.append(x)
                ques_col.controls=listtiles
                page.update()
            def qnch(e):
                listtiles.clear()
                x=ft.ListTile(title=ft.Text("Questions"))
                listtiles.append(x)
                x=ft.ListTile(leading=ft.IconButton(icon=ft.icons.ARROW_BACK),title=ft.Text("Back"),on_click=lnch)
                listtiles.append(x)
                bank=e.control.title.value
                q="select file from info where lesson = '{}';".format(bank)
                cur.execute(q)
                bank=cur.fetchall()[0][0]
                f=open(bank)
                r=f.read().split("###")
                for i in r:
                    y=i.strip()
                    listtiles.append(ft.ListTile(title=ft.Text(y),on_click=add))
                ques_col.controls=listtiles
                page.update()
            def  remove(e):
                if qp!=[]:
                    qp.pop()
                    header="\t\t{}\n\n".format(acc[1])
                    theqptext.value=header.title()
                    j=1
                    for i in qp:
                        theqptext.value=theqptext.value+"\n"+str(j)+". "+i
                        j+=1
                    page.update()    
            qp=[]
            listtiles=[ft.ListTile(title=ft.Text("Click here to witness our huge colletion of questions..."),on_click=classch)]
            qptile=[ft.ElevatedButton(text='see papers',on_click=getqp),ft.ElevatedButton(text='new qp',on_click=lambda _:page.go("/qp"))]
            global theqptext
            theqptext=ft.Text("Your question paper text comes here ......")
            ques_col=ft.Column(listtiles,scroll=ft.ScrollMode.ALWAYS,expand=True,height=page.height*0.5,width=page.width*0.4)
            page.views.append(
            ft.View(
                    "/qp",
                    [
                        ft.AppBar(title=ft.Text("A question paper in the making !")),
                        ft.Container(ft.Column([
                            ft.Row(
                                    [
                                    ft.Container(ft.Column([theqptext],scroll=ft.ScrollMode.ALWAYS,height=page.height*0.5,width=page.width*0.4),bgcolor=ft.colors.LIGHT_BLUE_100,border_radius=10,padding=ft.Padding(20, 20, 20, 20)),
                                    ft.Container(ques_col,bgcolor=ft.colors.LIGHT_BLUE_100,border_radius=10,padding=ft.Padding(20, 20, 20, 20))
                                    ],
                                    spacing=50,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                            ft.Row(
                                [
                                    ft.ElevatedButton("Remove",on_click=remove,width=200),
                                    ft.ElevatedButton("Save",on_click=lambda _: page.go("/save"),width=200)
                                ],
                                spacing=10,
                                alignment=ft.MainAxisAlignment.CENTER,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER
                                )],
                                height=page.height,
                                width=page.width,
                                alignment=ft.MainAxisAlignment.CENTER,
                                spacing=25,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                                
                                
                        )
                    ]
                ) 
            )
        elif page.route == "/save":
            def save(e):
                if b1.value:
                    f=open(path+'\\'+ b1.value +".txt","w")
                    f.write(theqptext.value)
                    f.close()
                    print(acc)
                    q="insert into {} value('{}','{}')".format(acc[3],b1.value,b1.value+".txt")
                    cur.execute(q)
                    mycon.commit()
                    page.views.pop()
                    page.views.pop()
                    page.update()
                    base()
            b1 = ft.TextField(label="File Name", width=300,)
            page.views.append(ft.View("/save",[ft.AppBar(title=ft.Text("Save your crafted ones!")),ft.Column(
                                                                        [b1,ft.ElevatedButton("SAVE",on_click=save,width=100)],
                                                                        alignment=ft.MainAxisAlignment.CENTER,
                                                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                                                        height=page.height,
                                                                        width=page.width,
                                                                        spacing=10)]))
        elif page.route=="/settings":
            def change(e):
                q="update acc set name='{}', institution='{}', subject='{}', username='{}', password='{}',phno={} where username='{}';".format(name_field.value,
                            institution_field.value,
                            subject_field.value,
                            username_field.value,
                            password_field.value,
                            phone_field.value,globals()['acc'][3])
                cur.execute(q)
                mycon.commit()
                q="select * from acc where username='{}'".format(username_field)
                cur.execute(q)
                res=cur.fetchall()
                acc=res[0]
            name_field = ft.TextField(label="Name", width=300,value=acc[0])
            institution_field = ft.TextField(label="Institution", width=300,value=acc[1])
            subject_field = ft.TextField(label="Subject", width=300,value=acc[2])
            username_field = ft.TextField(label="Username", width=300,value=acc[3])
            password_field = ft.TextField(label="Password", password=True, width=300,value=acc[4])
            phone_field = ft.TextField(label="Phone Number", width=300,value=acc[5])
            save_button = ft.ElevatedButton(text="save", on_click=change)
            page.views.append(ft.View("/register",[ft.AppBar(title=ft.Text("Settings")),ft.Container(content=ft.Column(
                        [
                            ft.Text("My Profile", size=30, weight=ft.FontWeight.BOLD),
                            name_field,
                            institution_field,
                            subject_field,
                            username_field,
                            password_field,
                            phone_field,
                            save_button,
                        ],
                        spacing=20,
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    width=500,
                    padding=20,
                    margin=ft.margin.symmetric(vertical=30),
                    bgcolor=ft.colors.WHITE,
                    border_radius=ft.border_radius.all(10),
                    shadow=ft.BoxShadow(
                        spread_radius=4,
                        blur_radius=10,
                        color=ft.colors.with_opacity(0.2, ft.colors.BLACK),
                    ))

                    ],
                        vertical_alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,scroll=ft.ScrollMode.ALWAYS))
        elif page.route=="/about us":
            

            # About Us Section
            about_us_section = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Who We Are",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLUE_GREY_900,
                        ),
                        ft.Text(
                            "We are a passionate team dedicated to delivering top-notch solutions for our customers. "
                            "Our mission is to innovate, inspire, and empower individuals and organizations to achieve their goals.",
                            size=18,
                            color=ft.colors.GREY,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Image(
                            src="https://via.placeholder.com/600x200.png?text=Our+Mission",  # Placeholder image
                            fit=ft.ImageFit.CONTAIN,
                            width=600,
                            height=200,
                        ),
                    ],
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(40, 40, 40, 40),
            )

            # Team Section
            team_section = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Meet Our Team",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLUE_GREY_900,
                        ),
                        ft.Row(
                            [
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.CircleAvatar(
                                                content=ft.Text("A", size=20, color=ft.colors.WHITE),
                                                radius=40,
                                                bgcolor=ft.colors.LIGHT_BLUE,
                                            ),
                                            ft.Text("Alice", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("CEO & Founder", text_align=ft.TextAlign.CENTER),
                                        ],
                                        spacing=10,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    width=180,
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.CircleAvatar(
                                                content=ft.Text("B", size=20, color=ft.colors.WHITE),
                                                radius=40,
                                                bgcolor=ft.colors.LIGHT_GREEN,
                                            ),
                                            ft.Text("Bob", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("Lead Developer", text_align=ft.TextAlign.CENTER),
                                        ],
                                        spacing=10,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    width=180,
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.CircleAvatar(
                                                content=ft.Text("C", size=20, color=ft.colors.WHITE),
                                                radius=40,
                                                bgcolor=ft.colors.PINK,
                                            ),
                                            ft.Text("Charlie", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("Designer", text_align=ft.TextAlign.CENTER),
                                        ],
                                        spacing=10,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    width=180,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=20,
                        ),
                    ],
                    spacing=30,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                padding=ft.Padding(40, 40, 40, 40),
            )

            # Feedback Section (Interactive)
            feedback_section = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "We Value Your Feedback",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLUE_GREY_900,
                        ),
                        ft.TextField(
                            label="Your Name",
                            width=400,
                        ),
                        ft.TextField(
                            label="Your Email",
                            width=400,
                        ),
                        ft.TextField(
                            label="Your Feedback",
                            multiline=True,
                            height=100,
                            width=400,
                        ),
                        ft.ElevatedButton(
                            text="Submit Feedback",
                            on_click=lambda _: page.snack_bar.show(
                                ft.SnackBar(ft.Text("Thank you for your feedback!"), open=True)
                            ),
                        ),
                    ],
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(40, 40, 40, 40),
            )

            # Footer Section
            footer = ft.Container(
                content=ft.Text(
                    "© 2024 My Website - All Rights Reserved",
                    size=14,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                bgcolor=ft.colors.BLUE_GREY_900,
                padding=ft.Padding(10, 10, 10, 10),
            )
            page.views.append(
                ft.View(
                    "/about us",
                    [ft.AppBar(title=ft.Text("About us")),
                        about_us_section,
                        team_section,
                        feedback_section,
                        footer,
                    ],scroll=ft.ScrollMode.AUTO
                )
            )
        elif(page.route=="/contact"):
            # Contact Info Section
            contact_info_section = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Get in Touch",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLUE_GREY_900,
                        ),
                        ft.Text(
                            "We'd love to hear from you! Whether you have a question about features, pricing, or anything else, our team is ready to answer your questions.",
                            size=18,
                            color=ft.colors.GREY,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Row(
                            [
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Icon(name=ft.icons.EMAIL, size=30, color=ft.colors.BLUE_GREY_900),
                                            ft.Text("Email", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("support@example.com", text_align=ft.TextAlign.CENTER),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    padding=ft.Padding(20,20,20,20),
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Icon(name=ft.icons.PHONE, size=30, color=ft.colors.BLUE_GREY_900),
                                            ft.Text("Phone", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("+123 456 7890", text_align=ft.TextAlign.CENTER),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    padding=ft.Padding(20,20,20,20),
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Icon(name=ft.icons.LOCATION_ON, size=30, color=ft.colors.BLUE_GREY_900),
                                            ft.Text("Address", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text("123 Main Street, City, Country", text_align=ft.TextAlign.CENTER),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    padding=ft.Padding(20,20,20,20),
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                    ],
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(40, 40, 40, 40),
            )

            # Contact Form Section
            contact_form_section = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Contact Form",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.BLUE_GREY_900,
                        ),
                        ft.TextField(
                            label="Your Name",
                            width=400,
                        ),
                        ft.TextField(
                            label="Your Email",
                            width=400,
                        ),
                        ft.TextField(
                            label="Your Message",
                            multiline=True,
                            height=100,
                            width=400,
                        ),
                        ft.ElevatedButton(
                            text="Send Message",
                            on_click=lambda _: page.snack_bar.show(
                                ft.SnackBar(ft.Text("Thank you for reaching out! We will get back to you soon."), open=True)
                            ),
                        ),
                    ],
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(40, 40, 40, 40),
                
            )

            # Footer Section
            footer = ft.Container(
                content=ft.Text(
                    "© 2024 Contact Us Page - All Rights Reserved",
                    size=14,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                bgcolor=ft.colors.BLUE_GREY_900,
                padding=ft.Padding(10, 10, 10, 10),
            )
            page.views.append(
                ft.View(
                "/contact",
                [
                    ft.AppBar(title=ft.Text("Contact")),
                    contact_info_section,
                    contact_form_section,
                    footer,
                ],
                scroll=ft.ScrollMode.AUTO
                )
            )
    
    home()
    def view_pop(e):
        if len(page.views)>1:
            page.views.pop()
        page.update()
    page.on_route_change=route_change
    page.on_view_pop=view_pop
    
ft.app(main)
