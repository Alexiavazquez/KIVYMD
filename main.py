from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.menu import MDDropdownMenu

KV = '''
MDScreen:

    MDTopAppBar:
        title: "Mi Aplicación"
        right_action_items: [["dots-vertical", lambda x: app.abrir_menu(x)]]

    MDLabel:
        id: etiqueta
        text: "Selecciona una opción del menú"
        halign: "center"
        pos_hint: {"center_y": 0.5}
'''

class MiApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        pantalla = Builder.load_string(KV)

        menu_items = [
            {
                "text": "Inicio",
                "on_release": lambda x="Inicio": self.seleccionar_opcion(x),
            },
            {
                "text": "Configuración",
                "on_release": lambda x="Configuración": self.seleccionar_opcion(x),
            },
            {
                "text": "Acerca de",
                "on_release": lambda x="Acerca de": self.seleccionar_opcion(x),
            },
        ]

        self.menu = MDDropdownMenu(
            items=menu_items,
            width_mult=3,
        )

        self.pantalla = pantalla
        return pantalla

    def abrir_menu(self, boton):
        self.menu.caller = boton
        self.menu.open()

    def seleccionar_opcion(self, texto):
        self.pantalla.ids.etiqueta.text = f"Seleccionaste: {texto}"
        self.menu.dismiss()

if __name__ == "__main__":
    MiApp().run()