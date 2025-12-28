import tkinter.filedialog
import tkinter, base64, os
root = tkinter.Tk()
root.title("PyInstaller Builder")
tkinter.Label(text="Builder\n").pack()

def tosimport():
    TOS.insert(tkinter.INSERT, open(tkinter.filedialog.askopenfilename(), "r").read())
def zipimport():
    temp = tkinter.filedialog.askopenfilename()
    ContentDir.set(temp)
    Name.set(os.path.splitext(os.path.basename(temp))[0])
def folderimport():
    DirPlace.set(tkinter.filedialog.askdirectory())
tkinter.Label(text="Name").pack()
Name = tkinter.StringVar()
tkinter.Entry(textvariable=Name).pack()

tkinter.Label(text="Terms of service").pack()
TOS = tkinter.Text(width=40, height=12)
TOS.pack()
tkinter.Button(text="Import", command=tosimport).pack()

tkinter.Label(text="Run file after installing").pack()
OpenFile = tkinter.StringVar()
tkinter.Entry(textvariable=OpenFile).pack()

tkinter.Label(text="File to run from shortcut").pack()
OpenFileShortcut = tkinter.StringVar()
tkinter.Entry(textvariable=OpenFileShortcut).pack()


tkinter.Label(text="Default user installation folder").pack()
Folder = tkinter.StringVar()
Folder.set("Documents")
tkinter.Entry(textvariable=Folder).pack()

tkinter.Label(text="ZIP Directory").pack()
ContentDir = tkinter.StringVar()
tkinter.Entry(textvariable=ContentDir).pack()
tkinter.Button(text="Select", command=zipimport).pack()

tkinter.Label(text="Where to build").pack()
DirPlace = tkinter.StringVar()
tkinter.Entry(textvariable=DirPlace).pack()
tkinter.Button(text="Select", command=folderimport).pack()

tkinter.Label(text="").pack()

def Build():
    with open(ContentDir.get(), 'rb') as f:
        zip_content = f.read()
    content = base64.b64encode(zip_content).decode('utf-8')

    config = f'''Content = "{content}"
Name = "{Name.get()}"
Tos = """{TOS.get("1.0", tkinter.END)}"""
DefaultUserFolder = "{Folder.get()}"
OpenFile = "{OpenFile.get()}"
DesktopShortcutFile = "{OpenFileShortcut.get()}"'''
    file = """import tkinter, os, subprocess, zipfile, base64
import tkinter.filedialog
import tkinter.messagebox
windows = os.name
if windows == "nt":
    windows = True
else:
    windows = False
page = 0
os.chdir(os.path.expanduser("~"))
root = tkinter.Tk()
root.title("Setup")
root.resizable(0,0)
top = tkinter.Label(text="Welcome to setup!")
top.grid(row=1,column=1,columnspan=2)
dynamic = tkinter.Label(text=f"You're now installing: {Name}")
dynamic.grid(row=2,column=1,columnspan=2)
dynamic2 = tkinter.Label(text="owo")
dynamic3 = tkinter.Label(text="owo")
dynamic4 = tkinter.Label(text="owo")
dynamic5 = tkinter.Label(text="owo")
def goback():
    global page
    page -= 2
    pagechange()
def openapp():
    global dire, OpenFile, direold
    dire = direold
    if OpenFile == "":
        if windows:
            subprocess.run(f'explorer {dire}', shell=True)
        else:
            subprocess.run(f'xdg-open "{dire}"', shell=True)
    else:
        if windows:
            subprocess.Popen([os.path.join(dire, OpenFile)], shell=True)
        else:
            if os.access(os.path.join(dire, OpenFile), os.X_OK):
                subprocess.Popen([os.path.join(dire, OpenFile)])
            else:
                subprocess.Popen(['xdg-open', os.path.join(dire, OpenFile)])
    root.destroy()
def changefolder():
    global path, dire
    path = tkinter.filedialog.askdirectory()
    dire.set(path)
def pagechange():
    global page, dynamic, Tos, dynamic2, dire, dynamic3, dynamic4, desktopsh, dynamic5, removepr, direold
    page += 1
    if page == 0:
        top.config(text="Welcome to setup!")
        dynamic.destroy()
        dynamic = tkinter.Label(text=f"You're now installing: {Name}")
        continueb.config(text="Continue")
        dynamic.grid(row=2,column=1,columnspan=2)
        back.config(state="disabled")
    if page == 1:
        back.config(state="normal")
        dynamic.destroy()
        top.config(text="Terms of Service")
        dynamic = tkinter.Text()
        dynamic.grid(row=2,column=1,columnspan=2)
        dynamic.insert(tkinter.INSERT, Tos)
        dynamic.config(state="disabled", width=40, height=12)
        continueb.config(text="I agree")
        back.grid(row=3)
        continueb.grid(row=3)
        continueb.config(state="normal")
        dynamic2.destroy()
        dynamic3.destroy()
        dynamic4.destroy()
        dynamic5.destroy()
    elif page == 2:
        dynamic.destroy()
        dynamic2.destroy()
        dynamic3.destroy()
        dynamic4.destroy()
        dynamic5.destroy()
        top.config(text="Installation")
        dynamic = tkinter.Label(text="Where would you like to install this program?")
        dynamic.grid(row=2,column=1,columnspan=2)
        dire = tkinter.StringVar()
        dire.set(os.path.join(os.path.expanduser(os.path.join("~", os.path.normpath(DefaultUserFolder))), Name))
        dynamic2 = tkinter.Entry(textvariable=dire)
        dynamic2.grid(row=3,column=1)
        dynamic3 = tkinter.Button(text="Select", command=changefolder)
        dynamic3.grid(row=3,column=2)
        desktopsh = tkinter.IntVar()
        desktopsh.set(0)
        dynamic4 = tkinter.Checkbutton(text="Desktop Shortcut", variable=desktopsh, onvalue=1, offvalue=0)
        dynamic4.grid(row=4,column=1)
        removepr = tkinter.IntVar()
        removepr.set(0)
        dynamic5 = tkinter.Checkbutton(text="Remove Installer", variable=removepr, onvalue=1, offvalue=0)
        dynamic5.grid(row=4,column=2)
        continueb.config(text="Install")
        back.config(text="Back")
        back.grid(row=5)
        continueb.grid(row=5)
    elif page == 3:
        try:
            dynamic5.destroy()
            dynamic4.destroy()
            dynamic3.destroy()
            dynamic2.destroy()
            dynamic.destroy()
            top.config(text="Please wait while program is installing...")
            dire = dire.get()
            dire = os.path.normpath(dire)
            if not os.path.exists(dire):
                os.makedirs(dire)
            back.config(state="disabled")
            continueb.config(state="disabled")
            zip_data = base64.b64decode(Content)
            with open('tempinstaller.zip', 'wb') as temp_zip_file:
                temp_zip_file.write(zip_data)
            direold = dire
            with zipfile.ZipFile('tempinstaller.zip', 'r') as zip_ref:
                zip_ref.extractall(dire)
            dire = direold
            try:
                os.remove(os.path.join(os.path.expanduser("~"), "tempinstaller.zip"))
            except Exception as e:
                print(e)
            pagechange()
        except Exception as e:
            print(e)
            top.config(text="Something went wrong...")
            tkinter.Label(text='''We are sorry for this mistake,
this is not your fault.''').grid(row=2,column=1,columnspan=2)
            continueb.config(state="normal",text="Finish",command=root.destroy)
            continueb.grid(columnspan=2, column=1)
            back.destroy()
            dynamic5.destroy()
            dynamic4.destroy()
            dynamic3.destroy()
            dynamic2.destroy()
            dynamic.destroy()
            if os.path.exists("temp.zip"):
                os.remove("temp.zip")
    elif page == 4:
        if desktopsh.get():
            if not DesktopShortcutFile == "":
                dire = os.path.join(dire, DesktopShortcutFile)
            if windows:
                temp = f'''
                $ShortcutPath = "$env:USERPROFILE\Desktop\{Name}.lnk"
                $TargetPath = "{dire}"
                $WshShell = New-Object -ComObject WScript.Shell
                $Shortcut = $WshShell.CreateShortcut($ShortcutPath)
                $Shortcut.TargetPath = $TargetPath
                $Shortcut.Save()
                '''
                subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-Command", temp])
            else:
                if os.access(os.path.join(dire, DesktopShortcutFile), os.X_OK):
                    execu = f'open "{dire}"'
                else:
                    execu = f'xdg-open "{dire}"'
                shortcut_path = os.path.join(os.path.join(os.path.expanduser("~"), "Desktop"), f"{Name}.desktop")
                desktop_file_content = f'''[Desktop Entry]
Name={Name}
Comment=Shortcut to {Name}
Exec={execu}
Terminal=false
Icon=application-x-executable
Type=Application'''
                with open(shortcut_path, 'w') as desktop_file:
                    desktop_file.write(desktop_file_content)
        if removepr.get():
            os.remove(os.path.abspath(__file__))
        top.config(text=f"Thank you for installing {Name}!")
        tkinter.Label(text="Your program has been successfully installed!").grid(row=2,column=1)
        if OpenFile == "":
            back.config(text="Open folder and finish", state="normal", command=openapp)
        else:
            back.config(text=f"Run '{OpenFile}' and finish", state="normal", command=openapp)
        continueb.config(text="Finish", state="normal", command=root.destroy)
continueb = tkinter.Button(text="Continue", command=pagechange)
continueb.grid(row=3,column=2)
back = tkinter.Button(text="Back", command=goback, state="disabled")
back.grid(row=3,column=1)
root.mainloop()"""
    if DirPlace.get() == "":
        DirPlace.set(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(DirPlace.get(), Name.get() + "_installer.pyw"), "w") as filenew:
        filenew.write(config + "\n" + file)

tkinter.Button(text="Build", command=Build).pack()

root.mainloop()
