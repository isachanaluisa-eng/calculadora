import re
from datetime import datetime
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import platform
from kivy.properties import StringProperty, ListProperty, BooleanProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.behaviors import CircularRippleBehavior
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.label import Label

# Solo fijar tamaño de ventana en escritorio (en Android rompe el layout)
if platform not in ("android", "ios"):
    Window.size = (360, 760)

KV = '''
#:import hex kivy.utils.get_color_from_hex

<CalcButton>:
    size_hint: None, None
    size: dp(68), dp(68)
    font_size: "28sp"
    bold: False
    color: 1, 1, 1, 1
    canvas.before:
        Color:
            rgba: self.bg_color
        Ellipse:
            pos: self.pos
            size: self.size

<HistoryItem>:
    orientation: "vertical"
    adaptive_height: True
    padding: [dp(16), dp(8), dp(16), dp(8)]
    spacing: dp(2)
    
    MDLabel:
        text: root.date_text
        font_style: "Caption"
        theme_text_color: "Custom"
        text_color: hex("#8E8E93")
        adaptive_height: True
        opacity: 1 if root.show_date else 0
        size_hint_y: None
        height: dp(22) if root.show_date else dp(0)

    MDLabel:
        text: root.expression
        font_style: "Body1"
        theme_text_color: "Custom"
        text_color: hex("#A0A0A0")
        adaptive_height: True

    MDLabel:
        text: "=" + root.result
        font_style: "H6"
        theme_text_color: "Custom"
        text_color: 1, 1, 1, 1
        adaptive_height: True

MDScreen:
    md_bg_color: 0, 0, 0, 1  # Fondo negro puro AMOLED

    MDBoxLayout:
        orientation: "vertical"
        padding: [dp(16), dp(12), dp(16), dp(20)]
        spacing: dp(10)

        # Barra superior con iconos de Historial y Calculadora Científica
        MDBoxLayout:
            size_hint_y: None
            height: dp(48)
            
            MDIconButton:
                icon: "history"
                theme_icon_color: "Custom"
                icon_color: hex("#A0A0A0")
                md_bg_color: hex("#1C1C1E")
                on_release: app.toggle_history()

            Widget:

            MDIconButton:
                icon: "calculator-variant"
                theme_icon_color: "Custom"
                icon_color: hex("#A0A0A0")
                md_bg_color: hex("#1C1C1E")

        # Pantalla de operaciones y resultado
        MDBoxLayout:
            orientation: "vertical"
            size_hint_y: 0.32
            padding: [dp(8), 0, dp(8), dp(10)]
            
            Widget:

            MDLabel:
                id: expr_label
                text: app.expression
                halign: "right"
                font_style: "H4"
                theme_text_color: "Custom"
                text_color: hex("#A0A0A0")
                adaptive_height: True

            MDLabel:
                id: res_label
                text: app.result_preview
                halign: "right"
                font_style: "H3"
                bold: True
                theme_text_color: "Custom"
                text_color: 1, 1, 1, 1
                adaptive_height: True

        # Fila superior de controles (siempre visible incluso con historial abierto)
        MDGridLayout:
            cols: 4
            spacing: dp(14)
            size_hint_y: None
            height: dp(76)
            padding: [dp(4), 0, dp(4), 0]

            CalcButton:
                text: "C"
                bg_color: hex("#48484A")
                on_release: app.clear_all()
            CalcButton:
                text: "×"
                bg_color: hex("#48484A")
                on_release: app.add_operator("*")
            CalcButton:
                text: "÷"
                bg_color: hex("#48484A")
                on_release: app.add_operator("/")
            CalcButton:
                text: "DEL"
                font_size: "20sp"
                bg_color: hex("#48484A")
                on_release: app.backspace()

        # Contenedor dinámico: Alterna entre Teclado Numérico y Vista de Historial
        MDBoxLayout:
            id: bottom_container
            orientation: "vertical"
            size_hint_y: 0.55

            # PANEL 1: Teclado Numérico Principal
            MDGridLayout:
                id: keypad_grid
                cols: 4
                spacing: dp(14)
                padding: [dp(4), dp(6), dp(4), 0]
                opacity: 0 if app.history_open else 1
                disabled: app.history_open
                size_hint_y: None if app.history_open else 1
                height: 0 if app.history_open else self.minimum_height

                # Fila 7 8 9 -
                CalcButton:
                    text: "7"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("7")
                CalcButton:
                    text: "8"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("8")
                CalcButton:
                    text: "9"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("9")
                CalcButton:
                    text: "−"
                    bg_color: hex("#48484A")
                    on_release: app.add_operator("-")

                # Fila 4 5 6 +
                CalcButton:
                    text: "4"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("4")
                CalcButton:
                    text: "5"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("5")
                CalcButton:
                    text: "6"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("6")
                CalcButton:
                    text: "+"
                    bg_color: hex("#48484A")
                    on_release: app.add_operator("+")

                # Fila 1 2 3 %
                CalcButton:
                    text: "1"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("1")
                CalcButton:
                    text: "2"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("2")
                CalcButton:
                    text: "3"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("3")
                CalcButton:
                    text: "%"
                    bg_color: hex("#48484A")
                    on_release: app.apply_percent()

                # Fila +/- 0 . =
                CalcButton:
                    text: "+/-"
                    font_size: "22sp"
                    bg_color: hex("#2C2C2E")
                    on_release: app.toggle_sign()
                CalcButton:
                    text: "0"
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit("0")
                CalcButton:
                    text: "."
                    bg_color: hex("#2C2C2E")
                    on_release: app.add_digit(".")
                CalcButton:
                    text: "="
                    bg_color: hex("#FF671F")  # Naranja característico
                    on_release: app.calculate()

            # PANEL 2: Vista de Historial
            MDBoxLayout:
                id: history_panel
                orientation: "vertical"
                opacity: 1 if app.history_open else 0
                disabled: not app.history_open
                size_hint_y: 1 if app.history_open else None
                height: self.minimum_height if app.history_open else 0

                # Indicador visual superior (barra gris pequeña)
                MDBoxLayout:
                    size_hint_y: None
                    height: dp(16)
                    Widget:
                    MDBoxLayout:
                        size_hint: None, None
                        size: dp(36), dp(4)
                        md_bg_color: hex("#48484A")
                        radius: [dp(2)]
                    Widget:

                # Cabecera del historial con título y botón de papelera
                MDBoxLayout:
                    size_hint_y: None
                    height: dp(48)
                    padding: [dp(8), 0, dp(8), 0]

                    MDLabel:
                        text: "Historial"
                        font_style: "H6"
                        bold: True
                        theme_text_color: "Custom"
                        text_color: 1, 1, 1, 1

                    MDIconButton:
                        icon: "trash-can-outline"
                        theme_icon_color: "Custom"
                        icon_color: hex("#A0A0A0")
                        on_release: app.clear_history()

                # Lista desplazable de operaciones guardadas
                MDScrollView:
                    MDBoxLayout:
                        id: history_list
                        orientation: "vertical"
                        adaptive_height: True
                        spacing: dp(8)
'''

class CalcButton(CircularRippleBehavior, ButtonBehavior, Label):
    bg_color = ListProperty([0.17, 0.17, 0.18, 1])

class HistoryItem(MDBoxLayout):
    date_text = StringProperty("")
    expression = StringProperty("")
    result = StringProperty("")
    show_date = BooleanProperty(True)

class CalculatorApp(MDApp):
    expression = StringProperty("")
    result_preview = StringProperty("")
    history_open = BooleanProperty(False)
    history_data = ListProperty([])

    def build(self):
        self.theme_cls.theme_style = "Dark"
        # Datos de ejemplo iniciales como en tu captura
        self.history_data = [
            {"date": "1 dic", "expr": "126+65", "res": "191"},
            {"date": "30 nov", "expr": "119−60", "res": "59"},
            {"date": "30 nov", "expr": "500÷59.000", "res": "0.008474576271186"},
        ]
        screen = Builder.load_string(KV)
        return screen

    def on_start(self):
        self.refresh_history_ui()

    def toggle_history(self):
        self.history_open = not self.history_open
        if self.history_open:
            self.refresh_history_ui()

    def add_digit(self, digit):
        if digit == "." and self.expression.endswith("."):
            return
        self.expression += digit
        self.update_preview()

    def add_operator(self, op):
        if not self.expression:
            return
        display_op = {"*": "×", "/": "÷", "-": "−", "+": "+"}[op]
        if self.expression[-1] in "×÷−+":
            self.expression = self.expression[:-1] + display_op
        else:
            self.expression += display_op

    def clear_all(self):
        self.expression = ""
        self.result_preview = ""

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_preview()

    def toggle_sign(self):
        if not self.expression:
            return
        if self.expression.startswith("-"):
            self.expression = self.expression[1:]
        else:
            self.expression = "-" + self.expression
        self.update_preview()

    def apply_percent(self):
        try:
            clean_expr = self._sanitize(self.expression)
            val = eval(clean_expr) / 100
            self.expression = self._format_number(val)
            self.result_preview = ""
        except Exception:
            pass

    def update_preview(self):
        try:
            clean_expr = self._sanitize(self.expression)
            if any(op in clean_expr for op in "+-*/") and clean_expr[-1] not in "+-*/":
                val = eval(clean_expr)
                self.result_preview = self._format_number(val)
            else:
                self.result_preview = ""
        except Exception:
            self.result_preview = ""

    def calculate(self):
        if not self.expression:
            return
        try:
            clean_expr = self._sanitize(self.expression)
            val = eval(clean_expr)
            res_str = self._format_number(val)

            # Guardar en historial con fecha actual
            meses = ["ene", "feb", "mar", "abr", "may", "jun",
                     "jul", "ago", "sep", "oct", "nov", "dic"]
            hoy = datetime.now()
            fecha_str = f"{hoy.day} {meses[hoy.month - 1]}"

            self.history_data.insert(0, {
                "date": fecha_str,
                "expr": self.expression,
                "res": res_str
            })

            self.expression = res_str
            self.result_preview = ""
            self.refresh_history_ui()
        except ZeroDivisionError:
            self.result_preview = "Error"
        except Exception:
            pass

    def refresh_history_ui(self):
        container = self.root.ids.history_list
        container.clear_widgets()
        last_date = None

        for item in self.history_data:
            show_date = (item["date"] != last_date)
            last_date = item["date"]

            widget = HistoryItem(
                date_text=item["date"],
                expression=item["expr"],
                result=item["res"],
                show_date=show_date
            )
            widget.bind(on_touch_down=lambda inst, touch, r=item["res"]: self._reuse_history(inst, touch, r))
            container.add_widget(widget)

    def _reuse_history(self, instance, touch, result_value):
        if instance.collide_point(*touch.pos):
            self.expression += result_value
            self.history_open = False
            self.update_preview()

    def clear_history(self):
        self.history_data = []
        self.refresh_history_ui()

    def _sanitize(self, expr):
        expr = expr.replace("×", "*").replace("÷", "/").replace("−", "-")
        return re.sub(r"(?<![\d.])0+(\d)", r"\1", expr)

    def _format_number(self, num):
        if isinstance(num, float) and num.is_integer():
            return str(int(num))
        return f"{num:.12g}"

if __name__ == "__main__":
    CalculatorApp().run()
