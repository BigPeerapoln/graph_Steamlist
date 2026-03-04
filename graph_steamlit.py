import networkx as nx
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# 1. Initialize Graph & Data
G = nx.Graph()
G.add_weighted_edges_from([
    ("A", "B", 4), ("A", "C", 2), ("A", "G", 6),
    ("B", "C", 7), ("B", "F", 5),
    ("C", "D", 8), ("C", "H", 3),
    ("D", "A", 3),
    ("F", "G", 2), ("F", "I", 3),
    ("H", "B", 7), ("H", "E", 4)
])

# 2. UI Elements Creating
out = widgets.Output()

# --- Styles ---
label_style = "<style>.bold-label { font-weight: bold; color: #2c3e50; }</style>"

# --- Node Section ---
node_input = widgets.Text(description="ชื่อ Node:", placeholder="เช่น Z")
btn_add_node = widgets.Button(description="➕ เพิ่ม Node", button_style='success', layout={'width': '150px'})
node_delete_input = widgets.Text(description="ลบ Node:", placeholder="ชื่อที่จะลบ")
btn_remove_node = widgets.Button(description="🗑️ ลบ Node", button_style='danger', layout={'width': '150px'})

# --- Edge Section ---
edge_u = widgets.Text(description="จาก:", placeholder="A", layout={'width': '180px'})
edge_v = widgets.Text(description="ไป:", placeholder="B", layout={'width': '180px'})
edge_w = widgets.FloatText(description="น้ำหนัก:", value=1.0, layout={'width': '150px'})
btn_add_edge = widgets.Button(description="🔗 เชื่อมเส้นทาง", button_style='info', layout={'width': '150px'})

# --- Pathfinding Section ---
path_start = widgets.Text(description="จุดเริ่ม:", placeholder="A")
path_end = widgets.Text(description="จุดจบ:", placeholder="I")
btn_find_path = widgets.Button(description="🚩 หาทางสั้นสุด", button_style='warning', layout={'width': '150px'})
btn_refresh = widgets.Button(description="🔄 รีเฟรชกราฟ", button_style='', layout={'width': '150px'})

# 3. Functions
def refresh_graph(b=None):
    with out:
        clear_output(wait=True)
        if not G.nodes():
            print("❌ ไม่พบข้อมูลในกราฟ")
            return
        plt.figure(figsize=(8, 5))
        pos = nx.kamada_kawai_layout(G, weight='weight')
        nx.draw(G, pos, with_labels=True, node_color='#A0CBE8', node_size=900, 
                edge_color='#ABB2B9', width=1.5, font_size=10, font_weight='bold')
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')
        plt.title("📍 ผังเครือข่ายปัจจุบัน (Network Map)")
        plt.axis('off')
        plt.show()

def add_node_clicked(b):
    if node_input.value:
        G.add_node(node_input.value.upper())
        node_input.value = ''
        refresh_graph()

def remove_node_clicked(b):
    target = node_delete_input.value.upper()
    if target in G.nodes():
        G.remove_node(target)
        node_delete_input.value = ''
        refresh_graph()

def add_edge_clicked(b):
    if edge_u.value and edge_v.value:
        G.add_edge(edge_u.value.upper(), edge_v.value.upper(), weight=edge_w.value)
        refresh_graph()

def find_path_clicked(b):
    with out:
        clear_output(wait=True)
        try:
            start, end = path_start.value.upper(), path_end.value.upper()
            path = nx.shortest_path(G, source=start, target=end, weight='weight')
            dist = nx.shortest_path_length(G, start, end, weight='weight')
            
            plt.figure(figsize=(8, 5))
            pos = nx.kamada_kawai_layout(G, weight='weight')
            path_edges = list(zip(path, path[1:]))
            
            nx.draw(G, pos, with_labels=True, node_color='#A0CBE8', node_size=900)
            nx.draw_networkx_nodes(G, pos, nodelist=[start, end], node_color='#F1C40F', node_size=1100)
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='#E74C3C', width=4)
            nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'))
            
            plt.title(f"✅ เส้นทางสั้นที่สุด: {start} ไป {end}")
            plt.axis('off')
            plt.show()
            print(f"📌 เส้นทาง: {' ➔ '.join(path)}")
            print(f"📏 ระยะทางรวม (Total Weight): {dist}")
        except:
            print("⚠️ ไม่พบเส้นทาง หรือชื่อ Node ไม่ถูกต้อง")

# 4. Assign Handlers
btn_add_node.on_click(add_node_clicked)
btn_remove_node.on_click(remove_node_clicked)
btn_add_edge.on_click(add_edge_clicked)
btn_find_path.on_click(find_path_clicked)
btn_refresh.on_click(refresh_graph)

# 5. Build Layout (Streamlined List Style)
header = widgets.HTML(f"{label_style}<h2 style='color:#2E86C1;'>🚀 Graph Management System</h2>")

node_box = widgets.VBox([
    widgets.HTML("<b class='bold-label'>1. จัดการโหนด (Node)</b>"),
    widgets.HBox([node_input, btn_add_node]),
    widgets.HBox([node_delete_input, btn_remove_node])
], layout={'border': '1px solid #ddd', 'padding': '10px', 'margin': '5px'})

edge_box = widgets.VBox([
    widgets.HTML("<b class='bold-label'>2. จัดการเส้นเชื่อม (Edge/Weight)</b>"),
    widgets.HBox([edge_u, edge_v, edge_w]),
    btn_add_edge
], layout={'border': '1px solid #ddd', 'padding': '10px', 'margin': '5px'})

path_box = widgets.VBox([
    widgets.HTML("<b class='bold-label'>3. วิเคราะห์เส้นทาง (Pathfinding)</b>"),
    widgets.HBox([path_start, path_end, btn_find_path])
], layout={'border': '1px solid #ddd', 'padding': '10px', 'margin': '5px'})

# Display everything
ui_panel = widgets.VBox([header, node_box, edge_box, path_box, btn_refresh])
display(ui_panel, out)

# Initial View
refresh_graph()
