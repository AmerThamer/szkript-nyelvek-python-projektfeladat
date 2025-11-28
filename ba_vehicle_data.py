import requests

API_KEY = "2cde79f6-2ac0-4c42-88a3-9e15208ee44e"
BASE_URL = "https://go.bkk.hu/api/query/v1/ws/otp/api/where/vehicles-for-route"

TRAM_ROUTES = {
    "1 Villamos": "BKK_3010",
    "1A Villamos": "BKK_3011",
    "2 Villamos": "BKK_3020",
    "2B Villamos": "BKK_3022",
    "3 Villamos": "BKK_3030",
    "4 Villamos": "BKK_3040",
    "6 Villamos": "BKK_3060",
    "12 Villamos": "BKK_3120",
    "14 Villamos": "BKK_3140",
    "17 Villamos": "BKK_3170",
    "19 Villamos": "BKK_3190",
    "23 Villamos": "BKK_3230",
    "24 Villamos": "BKK_3240",
    "28 Villamos": "BKK_3280",
    "28A Villamos": "BKK_3281",
    "37 Villamos": "BKK_3370",
    "37A Villamos": "BKK_3371",
    "37E Villamos": "BKK_3375",
    "41 Villamos": "BKK_3410",
    "42 Villamos": "BKK_3420",
    "47 Villamos": "BKK_3470",
    "48 Villamos": "BKK_3480",
    "49 Villamos": "BKK_3490",
    "50 Villamos": "BKK_3500",
    "51 Villamos": "BKK_3510",
    "51A Villamos": "BKK_3511",
    "52 Villamos": "BKK_3520",
    "56 Villamos": "BKK_3560",
    "56A Villamos": "BKK_3561",
    "59 Villamos": "BKK_3590",
    "59A Villamos": "BKK_3591",
    "59B Villamos": "BKK_3592",
    "60 Villamos": "BKK_3600",
    "61 Villamos": "BKK_3610",
    "61B Villamos": "BKK_3612",
    "62 Villamos": "BKK_3620",
    "62A Villamos": "BKK_3621",
    "69 Villamos": "BKK_3690"
}


def ba_get_active_vehicles(selected_name):
    route_id = TRAM_ROUTES.get(selected_name)

    if not route_id:
        return []

    params = {
        "key": API_KEY,
        "version": "2",
        "routeId": route_id,
        "related": "false"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        data = response.json()
        raw_list = data.get("data", {}).get("list", [])

        clean_vehicles = []
        for v in raw_list:
            if "location" in v:
                clean_vehicles.append({
                    "plate": v.get("licensePlate", "???"),
                    "lat": v["location"]["lat"],
                    "lon": v["location"]["lon"],
                    "status": "Aktív" if v.get("status") else "Inaktív"
                })
        return clean_vehicles

    except Exception:
        return []