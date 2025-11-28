import tkinter
from tkinter import ttk
import tkintermapview
from ba_vehicle_data import ba_get_active_vehicles, TRAM_ROUTES


class BA_MapApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("900x600")
        self.root.title("BA - Villamos Követő")
        self.active_line = None
        self.timer_id = None

        self.control_frame = tkinter.Frame(self.root)
        self.control_frame.pack(side=tkinter.TOP, fill=tkinter.X, padx=10, pady=10)

        self.label = tkinter.Label(self.control_frame, text="Válassz villamost:")
        self.label.pack(side=tkinter.LEFT)

        self.combo = ttk.Combobox(self.control_frame, values=list(TRAM_ROUTES.keys()), width=30)
        self.combo.pack(side=tkinter.LEFT, padx=10)
        if list(TRAM_ROUTES.keys()):
            self.combo.current(5)

        self.search_btn = tkinter.Button(self.control_frame, text="Keresés", command=self.ba_start_tracking)
        self.search_btn.pack(side=tkinter.LEFT)

        self.map_widget = tkintermapview.TkinterMapView(self.root, width=800, height=500, corner_radius=0)
        self.map_widget.pack(fill="both", expand=True)
        self.map_widget.set_position(47.4979, 19.0402)
        self.map_widget.set_zoom(12)

    def ba_start_tracking(self):
        line = self.combo.get()
        if not line:
            return

        self.active_line = line

        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        self.ba_update_loop()

    def ba_update_loop(self):
        vehicles = ba_get_active_vehicles(self.active_line)
        self.map_widget.delete_all_marker()

        if vehicles:
            for v in vehicles:
                self.map_widget.set_marker(v['lat'], v['lon'], text=f"{v['plate']} ({v['status']})")

        self.timer_id = self.root.after(10000, self.ba_update_loop)