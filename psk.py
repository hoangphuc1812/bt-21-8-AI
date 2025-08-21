import folium
import ipywidgets as widgets
from IPython.display import display, clear_output, HTML
import math, datetime

# ==============================
# 1. Danh sách 20 địa điểm
# ==============================
locations = {
    "Bến Thành": (10.772, 106.698),
    "Nhà Thờ Đức Bà": (10.779, 106.699),
    "Dinh Độc Lập": (10.776, 106.695),
    "Bitexco": (10.772, 106.704),
    "Chợ Bến Thành": (10.773, 106.699),
    "Landmark 81": (10.794, 106.722),
    "Thảo Cầm Viên": (10.789, 106.705),
    "Sân Bay Tân Sơn Nhất": (10.818, 106.652),
    "ĐH Quốc Gia": (10.878, 106.806),
    "AEON Tân Phú": (10.801, 106.616),
    "Bến xe Miền Đông": (10.803, 106.714),
    "Bến xe Miền Tây": (10.728, 106.635),
    "Khu Công Nghệ Cao": (10.841, 106.809),
    "ĐH Bách Khoa": (10.772, 106.660),
    "ĐH Kinh Tế": (10.772, 106.689),
    "ĐH Y Dược": (10.758, 106.662),
    "Nhà Hát Thành Phố": (10.776, 106.704),
    "Phố Đi Bộ Nguyễn Huệ": (10.774, 106.704),
    "Hồ Con Rùa": (10.782, 106.695),
    "Cầu Thủ Thiêm 2": (10.780, 106.715)
}

# ==============================
# 2. Hàm xác định mật độ xe theo giờ
# ==============================
def get_traffic_by_time():
    now = datetime.datetime.now().hour
    if 7 <= now <= 9 or 17 <= now <= 20:
        return "high"
    elif 6 <= now < 7 or 9 < now < 17 or 20 < now <= 22:
        return "medium"
    else:
        return "low"

# ==============================
# 3. Hàm tính tiền
# ==============================
def calculate_price(distance_km, weather="sunny", traffic="medium"):
    base_price = 10  # giá mở cửa (nghìn VND)
    per_km_rate = 5  # giá mỗi km (nghìn VND)

    price = base_price + distance_km * per_km_rate

    # thời tiết
    if weather == "rainy":
        price *= 1.3   # tăng 30%

    # mật độ xe
    if traffic == "medium":
        price *= 1.2
    elif traffic == "high":
        price *= 1.5

    return round(price, 1)

# ==============================
# 4. Hàm tính khoảng cách Haversine
# ==============================
def haversine(coord1, coord2):
    R = 6371
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

# ==============================
# 5. Widgets chọn
# ==============================
start_dd = widgets.Dropdown(options=list(locations.keys()), description="Start:")
end_dd = widgets.Dropdown(options=list(locations.keys()), description="End:")

weather_dd = widgets.Dropdown(options=[("Nắng 🌞", "sunny"), ("Mưa 🌧", "rainy")],
                              description="Thời tiết:")

btn = widgets.Button(description="🚖 Tính tuyến đường", button_style="success")

output = widgets.Output()

# ==============================
# 6. Hàm xử lý
# ==============================
def on_button_click(b):
    with output:
        clear_output()

        start, end = start_dd.value, end_dd.value
        if start == end:
            print("⚠️ Vui lòng chọn 2 địa điểm khác nhau.")
            return

        coord1, coord2 = locations[start], locations[end]

        # tính khoảng cách
        dist = haversine(coord1, coord2)

        # lấy mật độ xe theo giờ
        traffic = get_traffic_by_time()

        # tính tiền
        price = calculate_price(dist, weather_dd.value, traffic)

        # tạo bản đồ
        m = folium.Map(location=coord1, zoom_start=13)
        folium.Marker(coord1, tooltip=f"Start: {start}", icon=folium.Icon(color="green")).add_to(m)
        folium.Marker(coord2, tooltip=f"End: {end}", icon=folium.Icon(color="red")).add_to(m)
        folium.PolyLine([coord1, coord2], color="blue", weight=5).add_to(m)

        display(m)

        # in kết quả
        print(f"🕒 Giờ hiện tại: {datetime.datetime.now().strftime('%H:%M')}")
        print(f"📊 Mật độ xe (auto): {traffic}")
        print(f"📏 Quãng đường: {dist:.2f} km")
        print(f"💰 Giá tiền: {price}k VND")

btn.on_click(on_button_click)

# ==============================
# 7. Hiển thị giao diện
# ==============================
app_title = """
<div style="text-align:center; margin-bottom:15px;">
    <img src="https://cdn-icons-png.flaticon.com/512/854/854894.png" width="80">
    <h2 style="color:green;"> LUXEDRIVE 🚖</h2>
    <p style="color:#555;"> Hành trình của đẳng cấp </p>
</div>
"""

display(HTML(app_title))
display(widgets.VBox([start_dd, end_dd, weather_dd, btn, output]))
